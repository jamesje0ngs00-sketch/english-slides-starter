// HTML 슬라이드 검수: 오류·글자 넘침·아래 4cm 글자 검사 + 모든 슬라이드 최종 단계 스크린샷
// 사용법: node tools/check.js examples/manbok/out/파일.html
// 필요: npm i playwright (또는 이미 설치된 playwright), chromium
// 글자 영역: 무대 720px 중 위 568px (19cm 화면에서 아래 4cm에는 글자를 두지 않음, 그림은 상관없음)
const path = require('path'), fs = require('fs');
const { chromium } = require('playwright');
const SAFE = 568;
// 보이는 글자의 가장 아래 위치를 찾는다 (요소 상자가 아니라 글자 자체)
const lowText = (root, safe) => {
  const out = []; const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  let n; while ((n = w.nextNode())) {
    if (!n.textContent.trim()) continue;
    const el = n.parentElement; if (!el || el.closest('#bar')) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const r = document.createRange(); r.selectNodeContents(n);
    // 줄임(overflow: hidden)으로 가려진 글자는 세지 않는다
    let clip = Infinity; for (let a = el; a && a !== root.parentElement; a = a.parentElement) { const s = getComputedStyle(a); if (s.overflowY !== 'visible') clip = Math.min(clip, a.getBoundingClientRect().bottom) }
    for (const b of r.getClientRects()) if (b.height && b.top < clip && Math.min(b.bottom, clip) > safe + 1) { out.push(`${n.textContent.trim().slice(0, 18)}… (${Math.round(b.bottom)}px)`); break }
  } return out
};
// 서로 겹치면 안 되는 것들(주석·[A] 괄호·쪽 표시·머리글·정리 상자 등)이 겹치는지
const overlaps = (root) => {
  const R = e => e.getBoundingClientRect(), out = [];
  const boxes = [...root.querySelectorAll('.ann,.plbl,.page,.pills,.fhd,.segsum,.deepbtn,.cat,.fdots,.sdots,.scband h2,.blank')].filter(e => { const s = getComputedStyle(e); return s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > 0 && R(e).width > 0 }).map(e => ({ e, r: R(e), n: (e.className.split(' ')[0] || e.tagName) + ':' + (e.textContent || '').trim().slice(0, 10) }));
  root.querySelectorAll('.poemgrp').forEach(g => { const r = R(g); boxes.push({ e: g, r: { left: r.right - 66, right: r.right - 50, top: r.top + 6, bottom: r.bottom - 40 }, n: '[A] 괄호' }) });
  const card = root.querySelector('.bookcard'); if (card) boxes.push({ e: card, r: R(card), n: '지문 상자' });
  root.querySelectorAll('.blank').forEach(b => { const o = R(b), i = R(b.querySelector('.bx')); if (i.left < o.left + 2 || i.right > o.right - 2) out.push('빈칸 글자가 칸 밖으로: ' + b.textContent.trim()) });
  for (let i = 0; i < boxes.length; i++) for (let j = i + 1; j < boxes.length; j++) {
    const a = boxes[i], b = boxes[j]; if (a.e.contains(b.e) || b.e.contains(a.e)) continue;
    const w = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left), h = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
    if (w > 3 && h > 3) out.push(a.n + ' <-> ' + b.n);
  } return out
};
// 같은 문장 안에서 형광이 끊긴 곳(형광 사이가 문장 끝 없이 6자 이하)
const splitHl = (root) => {
  const out = []; root.querySelectorAll('.hl').forEach(h => { let s = '', n = h.nextSibling; while (n && n.nodeType === 3) { s += n.textContent; n = n.nextSibling }
    // 시 틀의 묶음 주석(.gann)으로 일부러 나눠 칠한 구절, 소설 지문에서 같은 번호로 골라 칠한 나열·대비 낱말(2026-11-06)은 빼고
    const grp = h.dataset.k && n && n.dataset && n.dataset.k === h.dataset.k && h.closest('.ln') && h.closest('.ln').querySelector('.gann[data-k="' + h.dataset.k + '"]');
    if (n && n.classList && n.classList.contains('hl') && !grp && !(h.dataset.k && n.dataset.k === h.dataset.k) && !h.matches('.rcir,.rbox') && !n.matches('.rcir,.rbox') && s.length <= 6 && !/[.?!”]/.test(s)) out.push(h.textContent.slice(-8) + '|' + s + '|' + n.textContent.slice(0, 8)) }); return out
};
(async () => {
  const file = path.resolve(process.argv[2]);
  const shots = path.join(path.dirname(file), 'shots'); fs.mkdirSync(shots, { recursive: true }); for (const f of fs.readdirSync(shots)) if (f.endsWith('.png')) fs.rmSync(path.join(shots, f));
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()) });
  await p.goto('file://' + file); await p.evaluate(() => { try { localStorage.clear(); sessionStorage.clear() } catch (e) { } });
  await p.reload(); await p.mouse.move(2, 2); await p.waitForTimeout(2600);
  await p.keyboard.press('x'); await p.waitForTimeout(400); // 예고편이 있으면 건너뛰기
  await p.keyboard.press('b'); await p.waitForTimeout(300); // 단계 등장 끄기 → 모든 요소 표시
  await p.waitForTimeout(2800); // 알림 글자가 사라질 때까지
  const N = await p.evaluate(() => document.querySelectorAll('.slide').length);
  await p.keyboard.press('Home');
  const low = [], sheetLow = [], over = [], split = [];
  for (let i = 0; i < N; i++) {
    await p.waitForTimeout(i === 0 ? 400 : 700);
    await p.screenshot({ path: path.join(shots, String(i).padStart(2, '0') + '.png') });
    const r = await p.evaluate(([i, safe, fn]) => { const f = eval(fn); return f(document.querySelectorAll('.slide')[i], safe) }, [i, SAFE, lowText.toString()]);
    if (r.length) low.push(`슬라이드 ${i}: ` + r.slice(0, 3).join(' · '));
    const ov = await p.evaluate(([i, f1, f2]) => { const s = document.querySelectorAll('.slide')[i]; return [eval(f1)(s), eval(f2)(s)] }, [i, overlaps.toString(), splitHl.toString()]);
    if (ov[0].length) over.push(`슬라이드 ${i}: ` + ov[0].slice(0, 3).join(' · '));
    if (ov[1].length) split.push(`슬라이드 ${i}: ` + ov[1].slice(0, 3).join(' · '));
    // 깊이 보기 버튼이 있으면 창을 열어 검사
    const deep = await p.$(`.slide:nth-child(${i + 1}) .deepbtn`);
    if (deep) {
      await deep.click(); await p.waitForTimeout(700);
      const s = await p.evaluate(([safe, fn]) => { const f = eval(fn), sh = document.getElementById('sheet'); return { t: f(sh, safe), scroll: sh.scrollHeight > sh.clientHeight + 1, title: (sh.querySelector('h2') || {}).textContent } }, [SAFE, lowText.toString()]);
      await p.screenshot({ path: path.join(shots, String(i).padStart(2, '0') + '_deep.png') });
      if (s.t.length || s.scroll) sheetLow.push(`${s.title}: ` + (s.scroll ? '창 안에서 스크롤 생김 ' : '') + s.t.slice(0, 2).join(' · '));
      await p.keyboard.press('Escape'); await p.waitForTimeout(500);
    }
    await p.keyboard.press('ArrowDown');
  }
  const issues = await p.evaluate(() => {
    const r = []; document.querySelectorAll('.slide').forEach((s, i) => {
      s.classList.add('cur'); s.querySelectorAll('.step').forEach(x => x.classList.add('on'));
      s.querySelectorAll('.card,.atext,.notes,.gcards,.gpeople,.ptext,.cap,.flow,.sens').forEach(el => { const bb = el.getBoundingClientRect(); if (bb.bottom > 708 || bb.top < 0) r.push(`슬라이드 ${i}: ${el.className} 아래로 넘침 (${Math.round(bb.bottom)}px)`) });
      s.classList.remove('cur')
    }); return r
  });
  await b.close();
  console.log(`슬라이드 ${N}장 · 스크린샷: ${shots}`);
  console.log(issues.length ? '넘침:\n  ' + issues.join('\n  ') : '넘침 없음');
  console.log(low.length ? `아래 4cm(${SAFE}px 아래) 글자:\n  ` + low.join('\n  ') : '아래 4cm 글자 없음');
  console.log(sheetLow.length ? '깊이 보기 창:\n  ' + sheetLow.join('\n  ') : '깊이 보기 창 문제 없음');
  console.log(over.length ? '겹침:\n  ' + over.join('\n  ') : '겹침 없음');
  console.log(split.length ? '끊긴 형광:\n  ' + split.join('\n  ') : '끊긴 형광 없음');
  console.log(errs.length ? '스크립트 오류:\n  ' + errs.join('\n  ') : '스크립트 오류 없음');
  process.exit(issues.length || low.length || sheetLow.length || over.length || split.length || errs.length ? 1 : 0);
})();
