# 2027학년도 수능 영어 43~45 → book.json · plan.json · deck.json   (python make_data.py)
import json, pathlib
D = pathlib.Path(__file__).parent
def dump(n, o): (D / n).write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding='utf-8', newline='\n')

A = """As soon as Andy got home,¦he buried his face¦in his pillow.
His body was tired,¦but his heart hurt more. As captain of his
school’s basketball team,¦he had missed two free throws¦in
the last minute,¦and his team lost to their rivals¦in the final.
“If only I’d stayed calm¦and made those shots,¦we would’ve
won,”¦he said to himself. He couldn’t even remember¦that he
had scored more points¦than any other player¦in the game.
“Andy, is something wrong?”¦his father asked anxiously¦
from outside his bedroom door,¦but (a)_he_ didn’t answer."""
B = """After some thought,¦Andy agreed to meet Mr. Johnson,¦the
school counselor. (b)_His_ warm welcome¦helped Andy
slowly explain his emotions¦and the guilt¦that kept him from
facing his teammates. After Andy finished his story,¦Mr.
Johnson said gently,¦“You seem to blame yourself¦because
you don’t want to disappoint your teammates. That shows
how much (c)_you_ care about them.” Then, he asked,¦“If a
teammate¦you cared about¦made the same mistake,¦would
you harshly blame him?” Andy thought for a moment¦and
realized¦that he would not."""
C = """Andy learned¦that sharing his feelings with someone¦could
help him manage them¦and find comfort. After thinking
about the conversation with Mr. Johnson,¦he couldn’t wait to
see his teammates. When he joined team training again,¦
everyone welcomed him back. Andy said to his teammates,¦
“I’m sorry. (d)_I_ was foolish¦to think¦you’d hate me.” “Of
course we don’t!”¦said his teammate Charles. “We are a
team,¦and we’re lucky¦to have a captain¦who cares about
his teammates¦as much as you do.” Charles added¦with a
smile,¦“Your performance was unbelievable! Nobody could
stop you!”"""
E = """For a few days,¦Andy hardly spoke to anyone,¦blaming
himself¦for losing the game¦and disappointing his teammates.
When Andy’s father learned why,¦he comforted Andy¦with
encouraging words. The next day,¦he suggested¦seeing the
school counselor. Andy wasn’t convinced. “I just want¦to
forget what happened. Then,¦what’s the point¦of talking to
someone about it?” His father reassured (e)_him_. “There might
be something¦you can learn¦from sharing your feelings.
Opening up your heart to the counselor¦and listening to his
advice¦will help.”"""
lines = []
for lab, t in (('(A)', A), ('(B)', B), ('(C)', C), ('(D)', E)):
    for i, s in enumerate(t.split('\n'), 1):
        lines.append([lab, i, 'p' if i == 1 else 'c', s])
dump('book.json', {'_note': '2027학년도 대학수학능력시험 영어 홀수형 8쪽 [43~45]을 문제지 줄 그대로. 첫 칸 단락, 둘째 칸 줄. ¦ = 끊어 읽기 자리.', 'lines': lines})

P = '<i class="bm" data-card="지칭추론"></i>'
T = '<i class="bm" data-card="시간표지"></i>'
segs = [
 dict(title='결승전에서 진 날', **{'from': ['(A)', 1], 'to': ['(A)', 4]},
  marks=[['As soon as Andy got home', 1], ['As captain', 2], ['had missed two free throws', 3]],
  notes=['<b>as soon as</b> + 주어 + 동사: ~하자마자', '전치사 <b>as</b> + 명사: ~로서 ↔ 접속사 as soon as', '<b>과거완료</b>: 집에 오기 전 경기에서 이미 놓침'],
  bg='img/seg1.jpg', tr=['Andy는 집에 도착하자마자 베개에 얼굴을 파묻었다. 그의 몸은 피곤했지만, 마음은 더 아팠다. 학교 농구팀의 주장으로서 그는 경기 마지막 1분 동안 자유투 두 개를 놓쳤고, 그의 팀은 결승전에서 라이벌 팀에게 패했다.']),
 dict(title='결승전에서 진 날', cont=True, **{'from': ['(A)', 5], 'to': ['(A)', 9]},
  marks=[['If only I’d stayed calm and made those shots, we would’ve won', 1], ['more points than any other player', 2], ['(a)he', 3]],
  notes=['<b>가정법 과거완료</b>: If only + had p.p.(~했더라면), would have p.p.', '비교급 + than any other + <b>단수 명사</b>: 최상급의 뜻', f'(a) he = <b>Andy</b>{P}'],
  tr=['“내가 침착함을 유지하고 그 슛들을 성공시켰더라면, 우리는 이겼을 텐데.”라고 그는 혼잣말했다. 그는 자신이 그 경기에서 다른 어떤 선수보다도 더 많은 점수를 득점했다는 것을 기억조차 못했다. “Andy, 무슨 일 있니?”라고 그의 아버지가 그의 침실 문 밖에서 걱정스럽게 물었지만, 그는 대답하지 않았다.']),
 dict(title='아버지의 권유', **{'from': ['(D)', 1], 'to': ['(D)', 5]},
  marks=[['For a few days', 1], ['hardly spoke', 2], ['blaming himself for losing the game and disappointing his teammates', 3]],
  notes=[f'시간 표지{T} → <b>(A) 다음 (D)</b>', '<b>hardly</b>: 거의 ~않다 ↔ hard: 열심히', '<b>분사구문</b>: blame A for B · for 뒤 동명사 둘(losing, disappointing)'],
  bg='img/seg2.jpg', tr=['며칠 동안 Andy는 경기에서 패배하고 팀원들을 실망시킨 것에 대해 자신을 탓하며 아무에게도 거의 말을 하지 않았다. Andy의 아버지는 그 이유를 알게 되자 격려의 말로 Andy를 위로했다. 다음 날, 그는 학교 상담 선생님을 만나 볼 것을 제안했다. Andy는 설득되지 않았다.']),
 dict(title='아버지의 권유', cont=True, **{'from': ['(D)', 6], 'to': ['(D)', 10]},
  marks=[['what’s the point of talking', 1], ['reassured (e)him', 2], ['something you can learn', 3], ['Opening up your heart to the counselor and listening to his advice', 4]],
  notes=['<b>what’s the point of -ing?</b>: ~하는 게 무슨 소용인가', '(e) him = <b>Andy</b>', '목적격 <b>관계대명사 생략</b>', '<b>동명사 주어</b> 둘이 and로 연결, 동사는 will help'],
  tr=['“저는 그저 일어난 일을 잊고 싶어요. 그런데 그 일에 대해 누군가와 이야기하는 게 무슨 소용이 있겠어요?” 아버지는 그를 안심시켰다. “네 감정을 다른 사람과 나누면서 배울 수 있는 무언가가 있을지도 몰라. 상담 선생님에게 마음을 열고 그분의 조언을 듣는 것이 도움이 될 거야.”']),
 dict(title='상담 선생님과의 대화', **{'from': ['(B)', 1], 'to': ['(B)', 4]},
  marks=[['After some thought, Andy agreed to meet', 1], ['(b)His warm welcome helped Andy slowly explain', 2], ['kept him from facing', 3]],
  notes=['상담을 권유받고 생각한 끝에 동의 → <b>(D) 다음 (B)</b>', 'help + 목적어 + <b>(to) 동사원형</b> · (b) His = <b>Mr. Johnson</b>', '<b>keep A from -ing</b>: A가 ~하지 못하게 하다'],
  bg='img/seg3.jpg', tr=['생각을 좀 한 후에, Andy는 학교 상담 선생님인 Johnson 선생님을 만나기로 동의했다. 그의 따뜻한 환대는 Andy가 자신의 감정과 그가 팀원들을 마주하지 못하게 했던 죄책감을 천천히 털어놓는 데 도움이 되었다.']),
 dict(title='상담 선생님과의 대화', cont=True, **{'from': ['(B)', 5], 'to': ['(B)', 10]},
  marks=[['how much (c)you care about them', 1], ['If a teammate you cared about made the same mistake, would you harshly blame him', 2], ['he would not', 3]],
  notes=['<b>간접의문문</b>: how much + 주어 + 동사 · (c) you = <b>Andy</b>', '<b>가정법 과거</b>: If + 과거동사, would + 동사원형', '반복 <b>생략</b>: would not (harshly blame him)'],
  tr=['Andy가 자신의 이야기를 마치자, Johnson 선생님은 “너는 팀원들을 실망시키고 싶지 않기 때문에 너 자신을 탓하는 것 같구나. 그것은 네가 팀원들을 얼마나 아끼는지를 보여 주는 거란다.”라고 부드럽게 말했다. 그러고 나서 그는 “네가 아끼는 팀원이 똑같은 실수를 했다면, 너는 그를 심하게 비난하겠니?”라고 물었다. Andy는 잠시 생각한 후, 자신은 그렇게 하지 않을 것이라는 사실을 깨달았다.']),
 dict(title='다시 팀으로', **{'from': ['(C)', 1], 'to': ['(C)', 5]},
  marks=[['sharing his feelings with someone', 1], ['help him manage them and find comfort', 2], ['After thinking about the conversation with Mr. Johnson', 3], ['couldn’t wait to see', 4]],
  notes=['<b>동명사 주어</b>, 동사는 could help', '목적어 뒤 동사원형 <b>manage와 find</b> 병렬', '(B)의 대화를 떠올림 → <b>(B) 다음 (C)</b>', '<b>can’t wait to-v</b>: 빨리 ~하고 싶다'],
  bg='img/seg4.jpg', tr=['Andy는 자신의 감정을 누군가와 나누는 것이 자신이 감정을 조절하고 위안을 얻는 데 도움이 될 수 있다는 것을 배웠다. Johnson 선생님과 나눈 대화에 대해 생각해 본 후, 그는 팀원들을 빨리 만나고 싶었다. 그가 다시 팀 훈련에 참여했을 때, 모두가 그가 돌아온 것을 환영했다.']),
 dict(title='다시 팀으로', cont=True, **{'from': ['(C)', 6], 'to': ['(C)', 11]},
  marks=[['(d)I was foolish to think', 1], ['as much as you do', 2]],
  notes=['형용사 + <b>to-v</b>: ~하다니(판단의 근거) · (d) I = <b>Andy</b>', '<b>대동사 do</b> = care about your teammates'],
  tr=['Andy는 팀원들에게 “미안해. 너희가 나를 미워할 거라고 생각하다니 내가 어리석었어.”라고 말했다. “당연히 우리는 널 미워하지 않아!”라고 그의 팀 동료인 Charles가 말했다. “우리는 한 팀이고, 너만큼 팀원들을 아끼는 주장이 있어서 우리가 행운이야.” Charles는 미소를 지으며 “네 경기력은 믿을 수 없을 정도로 대단했어! 아무도 널 막을 수 없었어!”라고 덧붙였다.']),
]
dump('plan.json', {'_note': '정답 순서 (A)→(D)→(B)→(C). 해석은 해설지 문장 그대로, 주석은 구문·어법·어휘 중심.', 'segs': segs})

S43 = '43. 주어진 글 (A)에 이어질 내용을 순서에 맞게 배열한 것으로 가장 적절한 것은?'
S44 = '44. 밑줄 친 (a)~(e) 중에서 가리키는 대상이 나머지 넷과 _다른_ 것은?'
S45 = '45. 윗글에 관한 내용으로 적절하지 _않은_ 것은?'
def sl(q, cat, stem, n, choice, ans, paras, exp, **k):
    return dict(q=q, cat=cat, stem=stem, n=n, choice=choice, ans=ans, blocks=[{'label': '[본문]', 'paras': paras}], exp=exp, **k)
o = lambda n, c, a, p, e: sl('43', '글의 순서', S43, n, c, a, p, e)
r = lambda n, c, who, p, e, **k: sl('44', '지칭 추론', S44, n, c, n == 2, p, e, v=['정답' if n == 2 else '오답', '→ ' + who], **k)
m = lambda n, c, p, e, **k: sl('45', '내용 불일치', S45, n, c, n == 3, p, e, **k)
slides = [
 o(1, '(B) - (D) - (C)', False, ['After some thought, {Andy agreed to meet Mr. Johnson}, the school counselor.', 'The next day, {he suggested seeing the school counselor}. Andy wasn’t convinced.'],
   ['상담을 *권유*받는 (D)가 만나기로 *동의*하는 (B)보다 먼저여야 함', '→ 사건의 앞뒤가 뒤집힘 ×']),
 o(2, '(C) - (B) - (D)', False, ['After thinking about {the conversation with Mr. Johnson}, he couldn’t wait to see his teammates.', 'After some thought, {Andy agreed to meet Mr. Johnson}, the school counselor.'],
   ['(C)는 Johnson 선생님과 *나눈 대화*를 떠올림, (A)에는 그 대화가 없음', '→ (A) 바로 뒤에 (C)가 올 수 없음 ×']),
 o(3, '(C) - (D) - (B)', False, ['When he joined team training again, {everyone welcomed him back}.', '{For a few days, Andy hardly spoke to anyone}, blaming himself for losing the game and disappointing his teammates.'],
   ['(C)에서 이미 팀에 *복귀*해 환영받음', '→ 다시 *말없이 자책*하는 (D)로 갈 수 없음 ×']),
 o(4, '(D) - (B) - (C)', True, ['The next day, {he suggested seeing the school counselor}.', '{After some thought, Andy agreed to meet Mr. Johnson}, the school counselor.', 'After thinking about {the conversation with Mr. Johnson}, he couldn’t wait to see his teammates.'],
   ['상담 *권유* → 만나기로 *동의* → *나눈 대화*를 떠올리고 복귀', '→ (A)-(D)-(B)-(C)로 자연스럽게 이어짐 ○']),
 o(5, '(D) - (C) - (B)', False, ['After thinking about {the conversation with Mr. Johnson}, he couldn’t wait to see his teammates.', 'After some thought, {Andy agreed to meet Mr. Johnson}, the school counselor.'],
   ['(A) 다음 *(D)*는 맞지만, (C)는 이미 *나눈 대화*를 떠올림', '→ 만나기로 동의하는 (B)가 (C)보다 먼저여야 함 ×']),
 r(1, '(a) he', 'Andy', ['“Andy, is something wrong?” {his father asked} anxiously from outside his bedroom door, but {(a)_he_ didn’t answer}.'],
   ['아버지의 물음에 *대답하지 않은* 사람 = *Andy*', '→ (a) he = Andy'], cards=[['(a) he', '지칭추론']]),
 r(2, '(b) His', 'Mr. Johnson', ['After some thought, Andy agreed to meet {Mr. Johnson}, the school counselor. {(b)_His_ warm welcome helped Andy} slowly explain his emotions and the guilt that kept him from facing his teammates.'],
   ['Andy를 *따뜻하게 맞이한* 사람 = *Mr. Johnson*', '→ (b)만 Mr. Johnson ○']),
 r(3, '(c) you', 'Andy', ['After Andy finished his story, {Mr. Johnson said} gently, “You seem to blame yourself because you don’t want to disappoint your teammates. That shows {how much (c)_you_ care about them}.”'],
   ['Johnson 선생님의 말을 *듣는* 사람 = *Andy*', '→ (c) you = Andy']),
 r(4, '(d) I', 'Andy', ['{Andy said to his teammates}, “I’m sorry. {(d)_I_ was foolish} to think you’d hate me.”'],
   ['팀원들에게 사과하며 *말하는* 사람 = *Andy*', '→ (d) I = Andy']),
 r(5, '(e) him', 'Andy', ['{Andy wasn’t convinced}. “I just want to forget what happened. Then, what’s the point of talking to someone about it?” {His father reassured (e)_him_}.'],
   ['아버지가 *안심시킨* 사람 = 설득되지 않던 *Andy*', '→ (e) him = Andy']),
 m(1, 'Andy는 농구 결승전에서 다른 어떤 선수들보다 많이 득점했다.', ['He couldn’t even remember that he had {scored more points than any other player} in the game.'],
   ['more points *than any other player* = 다른 어떤 선수보다 많이 득점함', '→ 일치 ○']),
 m(2, 'Andy는 상담 교사의 질문을 듣고 잠시 동안 생각했다.', ['Then, {he asked}, “If a teammate you cared about made the same mistake, would you harshly blame him?” {Andy thought for a moment} and realized that he would not.'],
   ['질문을 들은 뒤 thought *for a moment* = 잠시 생각함', '→ 일치 ○']),
 m(3, 'Andy는 팀 훈련에 결국 복귀하지 않았다.', ['{When he joined team training again, everyone welcomed him back}.'],
   ['*joined* team training *again* = 팀 훈련에 다시 참여함', '→ ‘복귀하지 않았다’ ×'], deep=True),
 m(4, 'Charles는 Andy의 경기력을 칭찬했다.', ['Charles added with a smile, “{Your performance was unbelievable}! Nobody could stop you!”'],
   ['*performance* was *unbelievable* = 경기력이 대단했다고 칭찬함', '→ 일치 ○']),
 m(5, 'Andy의 아버지는 사정을 알고 Andy를 위로했다.', ['{When Andy’s father learned why, he comforted Andy} with encouraging words.'],
   ['*learned why* → *comforted* = 이유를 알게 되자 위로함', '→ 일치 ○']),
]
deck = {
 'meta': {'title': 'Andy의 자유투', 'author': '2027학년도 대학수학능력시험 영어', 'by': '2027학년도 수능 영어 · 장문 독해', 'kick': '영어 장문 독해 · 43~45',
  'key': 'eng-andy-4345-v1', 'save': 'Andy의자유투_43-45_수정본', 'template': 'literature', 'file': 'eng_andy_43-45_slides', 'credit': '제작 임정수',
  'trailer': {'key': 'img/keyart.jpg', 'shots': [['img/seg1.jpg', '자유투 두 개를 놓친 주장 Andy'], ['img/seg3.jpg', '상담 선생님에게 털어놓은 마음'], ['img/seg4.jpg', '다시 팀으로 돌아가는 길']]}},
 'concept_order': ['ex1', 'ex2', 'ex3'],
 'concepts': {
  'ex1': {'title': '주요 구문 — 지문에서 꼭 알아야 할 문장 구조', 'short': '구문', 'type': 'expr', 'rows': [
   ['*If only I’d stayed* calm …, we *would’ve won*', '((가정법 과거완료)): 지난 일과 반대되는 상상'],
   ['If a teammate … *made* …, *would* you *blame* him?', '((가정법 과거)): 지금 일의 상상'],
   ['*blaming himself* for losing the game …', '((분사구문)): ~을 탓하며'],
   ['*Opening up* … and *listening* … will help', '((동명사)) 주어 + 동사 will help'],
   ['something *(that) you can learn*', '목적격 ((관계대명사)) 생략'],
   ['had scored *more* points *than any other player*', '비교급 + than any other + ((단수 명사))']]},
  'ex2': {'title': '어법 포인트 — 어법 문제(29번)에 자주 나오는 것', 'short': '어법', 'type': 'expr', 'rows': [
   ['Andy *hardly* spoke to anyone', 'hardly: ((거의 ~않다)) ↔ hard: 열심히'],
   ['*how much you care* about them', '간접의문문 어순: 의문사 + ((주어 + 동사))'],
   ['as much as you *do*', '((대동사)) do = care about your teammates'],
   ['for *losing* the game and *disappointing* …', '전치사 for 뒤 ((동명사)) 병렬'],
   ['help him *manage* them and *find* comfort', 'help + 목적어 + ((동사원형)) 병렬'],
   ['*As* captain of his school’s basketball team', '전치사 as + 명사: ~((로서))']]},
  'ex3': {'title': '동사 패턴 · 숙어', 'short': '동사 · 숙어', 'type': 'expr', 'rows': [
   ['he *suggested seeing* the school counselor', 'suggest ((-ing)): ~하자고 제안하다'],
   ['the guilt that *kept him from facing* …', 'keep A ((from -ing)): A가 ~하지 못하게 하다'],
   ['*blaming* himself *for* losing the game', 'blame A ((for)) B: B 때문에 A를 탓하다'],
   ['he *couldn’t wait to see* his teammates', 'can’t wait ((to-v)): 빨리 ~하고 싶다'],
   ['*what’s the point of talking* to someone?', 'what’s the point of ((-ing)): 무슨 소용인가'],
   ['I was *foolish to think* you’d hate me', '형용사 + ((to-v)): ~하다니']]}},
 'cards': {
  '시간표지': {'title': '시간 표지(순서의 단서)', 'text': ['앞 단락과의 시간 관계를 알려 주는 말.', '예) For a few days · The next day · When he joined team training again', '이 글에서: (A) 경기 직후 → (D) ‘For a few days’(그 뒤 며칠 동안)']},
  '지칭추론': {'title': '지칭 추론(대명사 추적)', 'text': ['he·him·you·I가 누구를 가리키는지 바로 앞뒤 문장의 행동으로 확인하는 것.', '큰따옴표 안의 I는 말하는 사람, you는 듣는 사람이다.', '이 글에서: (c) you는 Johnson 선생님의 말을 듣는 Andy, (d) I는 팀원들에게 말하는 Andy']}},
 'slides': slides,
 'deep': {'45': {'title': '45번 — 선지마다 근거의 위치 찾기', 'html': '<table class="pt"><tr><th>선지</th><th>지문 위치</th><th>근거</th><th>판단</th></tr><tr><td>① 다른 선수보다 많이 득점</td><td>(A)</td><td>scored more points than any other player</td><td>○</td></tr><tr><td>② 질문을 듣고 잠시 생각</td><td>(B)</td><td>thought for a moment</td><td>○</td></tr><tr class="hot"><td>③ 팀 훈련에 복귀하지 않음</td><td>(C)</td><td><b>joined team training again</b></td><td>×</td></tr><tr><td>④ 경기력 칭찬</td><td>(C)</td><td>Your performance was unbelievable!</td><td>○</td></tr><tr><td>⑤ 사정을 알고 위로</td><td>(D)</td><td>learned why, he comforted Andy</td><td>○</td></tr></table><div class="dnote"><b>선지 순서</b> — 선지는 (A)~(D) 글자 순서로 나옴. 이야기 순서 (A)-(D)-(B)-(C)와 다르므로, <b>단락 글자</b>를 따라 근거를 찾으면 빠름.</div>'}},
 'words': [
  ['bury', '묻다, 파묻다', '동사 · [ˈberi]', '', 'buried'],
  ['captain', '(팀의) 주장', '명사 · [ˈkæptən]', ''],
  ['free throw', '(농구) 자유투', '명사구', '', 'free throws'],
  ['rival', '경쟁자, 경쟁 상대', '명사 · [ˈraɪvl]', 'rivalry(경쟁)', 'rivals'],
  ['anxiously', '걱정스럽게', '부사 · [ˈæŋkʃəsli]', 'anxious(걱정하는) · anxiety(걱정)'],
  ['hardly', '거의 ~않다', '부사 · [ˈhɑːrdli]', 'hard(열심히)와 구별'],
  ['disappoint', '실망시키다', '동사 · [dɪsəˈpɔɪnt]', 'disappointment(실망)', 'disappointing'],
  ['comfort', '위로하다', '동사 · [ˈkʌmfərt]', '명사로 ‘위안, 위로’', 'comforted'],
  ['counselor', '상담사, 상담 교사', '명사 · [ˈkaʊnsələr]', 'counsel(상담하다, 조언)'],
  ['convinced', '설득된, 확신하는', '형용사 · [kənˈvɪnst]', 'convince(설득하다, 확신시키다)'],
  ['reassure', '안심시키다', '동사 · [riəˈʃʊr]', 'reassurance(안심시키는 말)', 'reassured'],
  ['guilt', '죄책감', '명사 · [ɡɪlt]', 'guilty(죄책감이 드는)'],
  ['face', '마주하다, 직면하다', '동사 · [feɪs]', '명사로 ‘얼굴’', 'facing'],
  ['blame', '탓하다, 비난하다', '동사 · [bleɪm]', 'blame A for B', 'blaming'],
  ['harshly', '심하게, 호되게', '부사 · [ˈhɑːrʃli]', 'harsh(가혹한)'],
  ['performance', '경기력', '명사 · [pərˈfɔːrməns]', 'perform(수행하다)'],
  ['unbelievable', '믿을 수 없을 정도로 대단한', '형용사 · [ˌʌnbəˈliːvəbl]', 'believable(믿을 만한)']],
 'segs': [],
 'order': {'sub': '(A) 다음에 올 단락을 차례로 끌어다 놓으세요',
  'fixed': {'label': '(A)', 'first': 'As soon as Andy got home, he buried his face …', 'last': '… but {he didn’t answer}.'},
  'cards': [
   {'label': '(B)', 'first': '{After some thought}, Andy agreed to meet Mr. Johnson …', 'last': '… and realized that he would not.'},
   {'label': '(C)', 'first': 'Andy learned that … After thinking about {the conversation with Mr. Johnson} …', 'last': '… Nobody could stop you!”'},
   {'label': '(D)', 'first': '{For a few days}, Andy hardly spoke to anyone …', 'last': '… {listening to his advice will help}.”'}],
  'answer': ['(D)', '(B)', '(C)'], 'ok': ['(A)>(D)', '(D)>(B)', '(B)>(C)'],
  'hints': {'(A)>(B)': '(A)에는 상담 이야기가 없음 — 아직 만나기로 동의할 수 없음',
            '(A)>(C)': '(C)는 Johnson 선생님과 나눈 대화를 떠올림 — 아직 만나지 않음',
            '(D)>(C)': '(D) 끝은 상담 권유 — 아직 대화를 나누지 않음',
            '(B)>(D)': '(B)에서 이미 상담을 받음 — 다시 상담을 권유할 수 없음',
            '(C)>(B)': '(C)는 상담 뒤의 일 — 그 뒤에 상담을 받기로 동의할 수 없음',
            '(C)>(D)': '(C)에서 이미 팀에 복귀함 — 다시 말없이 자책할 수 없음'},
  'done': '정답 <b>④ (A) - (D) - (B) - (C)</b> · 며칠 동안의 자책과 권유 → 상담 → 팀 복귀'},
}
dump('deck.json', deck)
print('ok', len(lines), len(slides))
