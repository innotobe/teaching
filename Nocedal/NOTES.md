# Advanced Optimization (Fall 2026) — 챕터별 결정과 메모

덱을 만들거나 고치기 전에 이 파일을 먼저 읽는다. 새로 정한 것은 이 파일에 추가한다.
최종 기준 문서는 `lecture-plan-fall2026v3.pdf` (2026-10-09).

## 수업 전체

- 범위: Ch. 1–7, 12, 19. 시간이 되면 Ch. 10 (10월 22일 buffer, §10.1–10.3).
- 화/목, 영어 강의, 수강생 6명. 60분 영어 강의 + 10분 한국어 질의응답이 목표.
  75분 원테이크로 녹화해 YouTube에 올린다.
- 강의는 엄밀할 필요가 없다. 이해가 안 되면 학생이 책을 읽는다. 증명은 수업에서 다루지 않는다.
- 11월 9–18일 출장. 11월 10·12·17일은 학생 발표(Shampoo, SOAP, Muon; 2명씩 3조), 녹화.
- 중간고사 10월 20일 (Ch. 3–6). 기말 프로젝트: IPOPT로 작은 AC OPF를 풀고 log를 Ch. 3·12·19로 해석.
- 중간고사 문제지: `midterm-fall2026.pdf` / `src/midterm-fall2026.tex` (2026-10-27 업로드). Part A: T/F 20문항(장당 4개, Ch. 2–6, F는 이유 필수, 40점),
  Part B: 서술 2(Armijo vs Wolfe, PD가 필요한 방법과 아닌 방법)·풀이 2(indefinite B의 trust region, CG conjugate direction), 15점씩.
  모범답안은 public repo에 두지 않는다 (.tex는 답안 제거판). 다음 시험 출제 방침: 계산보다 "작은 예제 + 설명", T/F는 정리의 가정·역이 깨지는 경우 위주.
- 그림: 책 그림은 저작권 때문에 그대로 쓰지 않는다. 다시 그리되, 책 그림이 보여 주는 경우를 모두 포함한다.
- 이 repo는 교수님 본인이 보는 용도다. 학생에게 공지하는 자료가 아니다 (public이므로 시험 자료는 두지 않는다).

## 덱 현황 (repo 기준)

| 장 | 최신 PDF | `.tex` in `src/` | 비고 |
|---|---|---|---|
| 1–2 | ch01, ch02 | 없음 | |
| 3 | ch03 | 없음 | 12pt 재작성본(ch03v2)을 다른 대화에서 만들었으나 repo에는 아직 없음 |
| 4 | ch04 | 없음 | 본문 약 9pt (구 형식) |
| 5 | ch05v3 | ch05v3.tex | 현재 서식 기준 |
| 6 | ch06v2.4 | ch06v2.4.tex | 29장 (2026-10-13). ch06v2(37장)에서 수업에 안 쓰는 slide를 뺀 판. v2.2: H₀ slide, v2.3: SR1 유도 복원, v2.4: 7쪽·11쪽 문장 |
| 7 | ch07v3 | ch07v3.tex (ch07v2.tex도 보관) | 30장 (2026-11-02). v3: 4쪽 오타, 10쪽 Alg 7.2 셋째 if 분리, 12쪽 preconditioned subproblem 명시, 13쪽 Lanczos 안 다룸 표시, 8쪽 AD(책 §8.2 pp. 215–216 인용), 22쪽 IPOPT 한 줄 |
| 10 | ch10v2 | ch10v2.tex | 30장 (2026-10-10). 시간이 되면 10월 22일 |
| 12 | ch12v8 | ch12v8.tex | 25장 (2026-11-26). v7에 Example 12.9 그림 한 장 추가. ch12v7(24장), ch12v6(23장, v5와 같은 내용), ch12v4(35장), ch12v3(31장), ch12v2(27장), 구 ch12.pdf(17장)는 보관 |
| 19 | ch19v4 | ch19v4.tex | 35장 (2026-11-29). v3에 등식제약 QP 한 장(7쪽)을 더한 것. Ch. 15·16·Appendix B에서 Ch. 19가 쓰는 내용을 포함. ch19v3(34장)와 구 ch19.pdf는 보관. ch19v2는 대화에서만 오간 초안이라 repo에 없다. 한 장짜리 지도 ch19map, ch19map-overview(2026-12-04)는 덱이 아니다 |

Ch. 8, 9, 11, 16–18 덱도 있으나 수업 범위 밖이다.

## 챕터별

### Ch. 3
- Wolfe 조건 그림(Figure 3.3–3.5 대응)을 책을 베끼지 않고 다시 그렸다.
- 덱의 핵심 메시지: Wolfe 두 조건의 역할(Zoutendijk 증명에서 각각 어디에 쓰이는가), α = 1을 먼저 시도해야 빠른 국소 수렴이 나온다.

### Ch. 4
- §4.3 (subproblem의 정확한 해)는 넘긴다.
- Steihaug-CG: ch04 덱 14쪽에 Algorithm 7.2를 preview로 통째로 실었고(7·9·15·24·26쪽에도 언급), Ch. 5 덱은 포인터만(2·39쪽).
  "Ch. 4에서 이름만, Ch. 5에서 제대로"가 아니다 — 학생은 알고리즘은 본 상태이고, 왜 그렇게 멈춰도 되는지(Thm 7.3)는 Ch. 7이 처음이다 (2026-10-25 확인).

### Ch. 5
- 덱 35장(58 → 39 → 35). 숙제 5문제(4×4 Cholesky 손계산 포함).
- Nonlinear CG(§5.2)는 "linear CG에서 FR, PR 등을 만들 수 있다" 정도로 충분하다.
  어차피 BFGS/L-BFGS를 쓴다. 책 p. 124 이후는 정독하지 않는다.
- 책이 빠뜨리거나 증명 없이 넘기는 것: Thm 5.5와 (5.36)의 Chebyshev polynomial 논증,
  preconditioner C를 만들지 않고 M만으로 되는 이유, floating point에서 conjugacy가 무너지는 것,
  Lanczos와의 관계, CG-Steihaug와의 연결, PR+ global convergence 등 인용만 된 결과.

### Ch. 6
- 덱 37장 (2026-10-08). 수업: 10월 13일 BFGS(§6.1), 15일 SR1·Broyden·수렴(§6.2–6.4).
- 책에 증명이 있는 정리: Thm 6.1, 6.5, 6.6. 증명 없이 서술만: Thm 6.2, 6.3, 6.4, 6.7.
- 책이 빠뜨린 것:
  - (6.9)의 해가 DFP (6.13)이라는 유도. W^{1/2}로 변수를 바꾸면 projection 하나로 몇 줄에 나온다.
    (6.9)는 equality-constrained convex QP이고 closed form이 있다.
  - B ↔ H 변환 (Sherman–Morrison–Woodbury) 계산.
  - BFGS의 self-correction이 DFP보다 나은 이유: 서술만 있고 정량적 논증이 없다.
  - Nonconvex f에서 BFGS가 수렴하지 않는 예: Dai (2002, Wolfe line search),
    Mascarenhas (2004, exact line search). 덱에 "(Not in the book.)"으로 넣었다.
- 책 표기: Thm 6.4(ii)는 j = k−1, …, 1로 인쇄되어 있으나 j = 0까지 성립한다.
- 이름: DFP = Davidon–Fletcher–Powell, BFGS = Broyden–Fletcher–Goldfarb–Shanno.
  Powell은 Cambridge의 M. J. D. Powell (Princeton의 Warren Powell과 다른 사람).
- secant 발음: SEE-kənt (미국식).
- ch06v2.1 (2026-10-10): SR1 유도·존재 조건·Algorithm 6.2·Thm 6.1, 6.2, Broyden Thm 6.3, 6.4,
  Remarks on 6.5, Thm 6.7을 뺐다. 뺀 것은 Read 포인터로 쪽수만 남김. Reading Theorem 6.6(Dennis–Moré)은 남김.
- ch06v2.1에 추가 (Not in the book.):
  - Weighted norm = curvature를 고려한 error metric. 예: ∇²f = diag(1000, 0.001), B = ∇²f + I.
    해는 W에 Wy = s로만 의존하므로 Ḡ_k는 계산하지 않는다.
  - BFGS vs DFP 실험 (strong Wolfe, c₂ = 0.9, α = 1 먼저): quadratic n = 10, eigenvalues 1–100,
    H₀ = 10⁻⁴I에서 94 vs >5000, 10⁻²I에서 45 vs 249, I에서 11 vs 15; Rosenbrock H₀ = I에서 34 vs 84
    (BFGS 34는 책 p. 141과 일치). 이유: DFP는 B를 최소로 바꾸므로 B가 너무 큰 오류(짧은 step)가 남고,
    line search는 이를 고치지 못한다. BFGS가 남기는 H의 오류(긴 step)는 line search가 줄인다.
- ch06v2.2: H₀ slide에서 (6.21) 유도를 빼고 Read 포인터(p. 143)로 대체. (6.20)으로 scaling하면 BFGS iteration 수가
  초기 β에 거의 무관해진다는 실험 결과 추가 (β = 10⁻⁴, 10⁻², 1에서 43–44회; scaling 없이 94, 45, 11회).
  p. 143의 LDLᵀ(B-form) 구현은 책도 실익이 없다고 하므로 다루지 않는다.
- ch06v2.3: SR1 유도 slide(6.22)–(6.23)를 복원. 결과만 보면 어렵게 느껴지므로 유도를 보여 준다.
  끝에 σδ² = 1/[(y − Bs)ᵀs]를 대입하면 (6.24)가 된다는 한 줄을 추가.
- ch06v2.4: 7쪽에 weighted norm이 단위가 없는 이유 한 줄(B: [f]/[x]², W: [x]²/[f]).
  11쪽의 LDLᵀ 비용 문장을 "B_k 자체가 필요한 건 trust region(Ch. 4)과 SQP의 KKT system(Ch. 18)일 때,
  line search에는 H_k"로 교체.
- 공부용 숙제 후보: (A.28) 확인 → (6.19)를 B_k + UVᵀ로 쓰기 → (6.19)와 (6.17)의 곱이 I임을 숫자로 확인.
- (6.13) 유도는 W^{1/2} 변수 변환 → B̂u = u → projection 세 단계로 학생에게 공부용으로 낸다.

### Ch. 7
- 수업 (2026-11-02 확정): 10/27 §7.1(중간고사 직후라 전체 한국어), 10/29 당인리 발전소(서울복합화력) 현장학습,
  11/3 §7.2 L-BFGS까지, 11/5 Ch. 7 나머지(compact representation·요약) + 남는 시간에 교수님이 직접 돌려 본
  Adam·Shampoo·SOAP·Muon 결과(결과만 보여 주고 방법 설명은 안 함 — 발표 조 몫; 질문 하나: "L-BFGS는 왜 이 그래프에 없는가")
  + 발표 수업 당부. §7.3–7.4는 "왜 넘기는가"만 말한다 → ch07v2의 24–27쪽은 수업에서 넘긴다.
- 11/5 마무리용 두 가지: Nocedal 답장 메일 스크린샷(2026-11-02, "Very witty and fun 😊" — 이모티콘이 보이게 스크린샷으로)과
  이태원 할로윈 오디세우스(세이렌 장면, 전봇대에 자기를 묶은 분장) https://x.com/HodlKing21M/status/2116498869588766755
  — X 링크는 로그인 없이 안 열릴 수 있으니 수업 전 확인, 스크린샷 대비. 세이렌 = globalization(Wolfe 조건·Δ_k)로 15초 연결 가능.
- §7.1은 Ch. 3–6의 조립이다. 새로 나오는 것은 forcing sequence (7.3)와 Thm 7.3뿐. (7.3)의 η_k는 비율이라 0.5처럼 커도 되고,
  작아지는 쪽은 ϵ_k = η_k‖∇f_k‖의 ‖∇f_k‖다 ("η는 비율, ϵ은 절대값"). Thm 7.1은 η에 대해 tight(quadratic f에서 등호)이고,
  약한 점은 "sufficiently near"의 반경을 안 주는 것 — Ch. 3·4의 globalization이 그 반경 문제를 맡는다는 역할 분담으로 설명.
- 13쪽 Lanczos: Ch. 5에서 안 다뤘다. "수업에서 안 했고 몰라도 괜찮다"고 하고 넘어간다. 앞의 예제(Steihaug가 insignificant한
  negative curvature 방향을 받아들이는 경우)만 한 마디.
- Ch. 8(AD)은 스킵 유지. "AD 덕분에 L-BFGS를 덜 쓴다"는 말은 Hessian-vector product가 gradient 비용으로 나와 Newton–CG가
  실용화됐다는 뜻 — 덱 8쪽에 한 줄로 처리. L-BFGS를 실제로 밀어낸 건 AD가 아니라 stochastic gradient(y_k에 noise).
- 교수님 책 읽기 범위 (2026-11-01): 전체 정독은 안 함. pp. 166–167(Thm 7.1 derivation), 172–173(Thm 7.3 증명),
  177–180((7.21)–(7.23), 숙제 1·2 채점용)만.
- ch07v3 변경 목록 (2026-11-02 반영 완료). 8쪽 AD는 책에 있는 내용(§8.2 pp. 215–216: ∇²f d를 f 비용의 약 12배, n과 무관)이라 Read로 처리하고 JAX/PyTorch 언급만 (Not in the book.); 12쪽의 M = DᵀD 경계 검사 줄은 분량 때문에 뺌:
  1. 4쪽 "with ∇²f(x∗) **is** positive definite" → "positive definite" (책과 일치)
  2. 10쪽 Algorithm 7.2의 셋째 if(‖r_{j+1}‖ < ϵ_k)를 별도 줄로 — 세 종료 조건이 대칭이 되게
  3. 12쪽 preconditioning을 p̂ = Dp 변수로 다시 쓴 subproblem을 명시(ĝ_k, B̂_k 정의, ‖p̂‖ ≤ Δ_k), "(5.37)의 C 역할을 D가 한다" 한 줄,
     M = DᵀD만 쓰고 경계 검사는 (zᵀMz)^{1/2} ≥ Δ_k (Not in the book.), 기존 incomplete Cholesky·Alg 7.3은 Read로 압축
  4. 22쪽 IPOPT `hessian_approximation=limited-memory` = compact representation 한 줄 (Not in the book.) — 넣을지 교수님 결정
  5. 13쪽 "(Lanczos is not covered in this course; the example above is the point.)"
  6. 8쪽 AD 한 줄: forward-over-reverse로 ∇²f_k d를 gradient 한 번 비용에, JAX/PyTorch에서 Newton–CG 실용화 (Not in the book.);
     책 p. 184(§8.2 끝 Hessian-vector product 단락)를 Read로
- 숙제 3번(two-loop 손계산) 검산 완료: γ = 2/5, ρ = 1/2, r = (0.4, 0.2), H_k = [[0.6, −0.2], [−0.2, 0.4]]로 H_k∇f_k와 일치.
- 책 오식: p. 177의 "Algorithm 8.1"은 Algorithm 6.1이다.
- 책에 증명이 있는 정리: Thm 7.3. Thm 7.1, 7.2는 informal derivation, Thm 7.4는 증명 생략.
- 예전 ch07 덱에는 있고 ch07v2에 없는 것 (넣을지 미정):
  - CG-Steihaug의 model 감소가 B_k ≻ 0일 때 최적 감소의 절반 이상 (책 p. 173). 책에 있는 내용인데 v2에서 빠짐.
  - AD로 Hessian–vector product 계산 (forward-over-reverse). (Not in the book.)
  - IPOPT의 `hessian_approximation=limited-memory`가 compact representation. (Not in the book.)
  - Grid objective가 partially separable이라는 점. (Not in the book.)
- 예전 ch07 덱의 오류: m = 10, n = 10⁶에서 저장량 "80 MB"는 double precision 기준 160 MB.

### Ch. 10 (시간이 되면)
- Gauss–Newton은 B_k = J_kᵀJ_k를 고르는 방법, Levenberg–Marquardt는 그 model에 Ch. 4 trust region을 쓴 것.
- Ch. 4와 6만 있으면 되므로 Ch. 12 전에 넣을 수 있다. 전력계통 WLS state estimation이 Gauss–Newton이다.
- 덱 30장 (2026-10-10, ch05v2/ch06v2 서식). 책에 증명이 있는 것: Thm 10.1, Lemma 10.2, Thm 10.3. (10.30)은 유도만.
- "(Not in the book.)" 두 곳: Ch. 6과의 비교(GN은 B_k = JᵀJ를 고르는 것), 활용 사례(전력계통 WLS state estimation,
  ML의 generalized Gauss–Newton과 Shampoo — Morwani et al., ICLR 2025).
- Figure 10.1, 10.2는 TikZ로 다시 그렸다. (10.30)은 책의 ≈ 형태만 실었다.
- 숙제: Ex 10.1(a), 10.2, 10.3(a) + 손계산(r₁ = x−2, r₂ = x²−1, x₀ = 0: GN step 2, LM(λ=1) step 1,
  Newton step −2, Newton은 descent 아님) + (10.6) 모형에 GN 구현.

### Ch. 12
- 5회 → 4회(11월 3·5·19·24일) → Ch. 7이 11/3·5로 늘어나 11/19·24 두 회 (2026-11-02). 두 회는 부족하므로 11/26도 Ch. 12로 쓴다.
  Ch. 19는 두 회(§19.1–19.3) + IPOPT log 읽기 한 회면 충분 → 12/1·3·8. 12/10은 Optimiseus에서 안 간 장(8·9·10·11·13–18)을
  한국어로 개관하는 날("감독판 삭제 장면": 8·9·11 각 3분, 10 10분, 13–14 5분, 15–18 20분 — 19장의 경쟁자 SQP·augmented Lagrangian,
  17장 ℓ₁ penalty→restoration phase, 18장 KKT matrix·damped BFGS→IPOPT, FREEDOM이 SQP라는 것) + 남으면 토론. ch19v2 끝에 그 한 장을 붙인다.
  24일에 degeneracy, duality, sensitivity, AC OPF KKT 예제를 몰아넣었다. 여유가 생기면 이 장에 한 회를 돌려주는 것이 우선이다.
- Sensitivity(multipliers as sensitivities)는 FREEDOM의 미분(KKT implicit differentiation)과 겹친다.
- 기존 ch12.pdf(17장)는 구 형식(작은 폰트, 한 장에 내용 과다)이고 비유 표현이 있다
  ("the linearization lies", "tells the truth", "switches the constraint on and off"). `Read:` 표시도 없다.
- 증명 처리 (2026-10-10): 교수님은 증명을 전부 읽는다. 학생 reading assignment는 Thm 12.1(KKT) 증명의 구조,
  Thm 12.6(second-order sufficient), Lemma 12.2의 T_Ω ⊂ F 방향만. Lemma 12.2의 반대 방향, Thm 12.5, §12.6 MFCQ 세부는 뺀다.
  Ch. 12는 중간고사 범위 밖이므로 HW12에 증명의 한 단계를 묻는 문제를 넣는다
  (예: Thm 12.1 증명에서 LICQ가 쓰이는 곳, LICQ가 깨지는 예에서 그 단계가 실패하는 이유).

- 현황 (2026-11-21): 11/19는 발표 토론·IPOPT 데모로 끝났다. 남은 6회는 3 + 3으로 간다 (2026-11-21 결정):
  Ch. 12 세 회(11/24·26, 12/1), Ch. 19 세 회(12/3·8·10, IPOPT log 읽기 포함).
  12/10의 "안 간 장 개관" 수업은 하지 않는다 — 필요한 Ch. 15–18 내용은 ch19v2 안에 넣고, ch19v2 끝의 한 장(5분)만 남긴다.
  근거: Ch. 12는 51쪽으로 책에서 가장 긴 장이다 (Ch. 3–7은 29–36쪽, Ch. 19는 35쪽).
- 현황 (2026-11-26): Ch. 12는 11/24·26 두 회로 끝났다(ch12v8). 남은 수업일은 12/1·3·8·10 네 회이고 전부 Ch. 19에 쓸 수 있다.
  교수님 생각은 Ch. 19를 2–3회에 끝내는 것이다. 위의 "Ch. 12 세 회 + Ch. 19 세 회"는 지난 계획이다.
- 학생 선행 지식: 교수님의 convex optimization 기초 강의(3시간, `230412_SHS개론_인공지능최적화.pdf`, 106쪽)를 미리 보고 오게 한다.
  그 강의가 다룬 것: convex set·function, supporting hyperplane theorem, Lagrangian, dual function(concave, lower bound), weak·strong duality,
  Slater, KKT 네 조건과 complementary slackness(strong duality에서 유도, Boyd 방식), 1차원 KKT 예제.
  덱 표기는 Nocedal 그대로 둔다. 강의자료는 "어디까지 안다고 가정할지"를 정하는 데만 쓴다.
- ch12v2 (2026-11-21, 27장): 비유 표현 제거, `Read:` 추가. 빨간 Read(학생 reading)는 Lemma 12.2(i), Thm 12.3, Farkas(Lemma 12.4),
  Thm 12.1 조립(p. 329), Thm 12.6. Lemma 12.2(ii)와 Thm 12.5는 검은 글씨로 쪽수만. §12.6은 LICQ slide의 bullet 두 개(Lemma 12.7, MFCQ).
  Thm 12.1 증명은 "세 결과(Lemma 12.2, Thm 12.3, Farkas) + 조립 네 단계"로 구성했고 LICQ는 2단계(T = F)에서만 쓰인다.
  뺀 것: Figure 12.1·12.2·12.9·12.11·12.12, (12.15), Example 12.11·12.12(LP·QP dual), Lemma 12.15 본문, 구 덱의 Boyd 비교·SDP relaxation 언급.
  그림 여섯 개는 TikZ로 다시 그림(Fig 12.3, 12.4+12.5, 12.10, 12.13, 12.14, (12.32)); Figure 12.6·12.7(Example 12.3)은 표로 대체.
- 책 오식: p. 336 Example 12.9의 Lagrangian Hessian (1,1) 원소 −0.4는 −0.8이 맞다((12.73b)에 λ₁ = 0.3). 덱은 −0.8로 쓰고 표시. 결론은 같다.
  (12.63)에는 끝의 w가 빠져 있고, p. 344의 q : IRⁿ → IR은 IRᵐ이 맞다.
- (Not in the book.) 23쪽 dispatch 예제: min p₁² + 2p₂², p₁ + p₂ = 3, p₁ ≤ 1.5 → p* = (1.5, 1.5), λ₁* = 6, λ₂* = 3.
  수요·한계 perturbation의 비용 미분 6, −3이 (12.80)과 일치(수치 검산). AC OPF LMP 한 줄.
  "IPOPT의 Lagrangian은 f + λᵀg라서 (12.33)과 부호 반대" 한 줄은 IPOPT 문서로 확인하지 않았다 — 데모 출력으로 확인할 것.
- 숙제(ch12v2 27쪽)와 답: 1. Ex 12.17. 2. (책에 없음) (12.32), f = x₁: A(x*) = [[0, 2], [0, −1]] rank 1 → (12.41) Jacobian 단계 실패,
  d = (1, 0) ∈ F \ T, ∇f = (1, 0)은 active gradient의 span 밖 → Thm 12.1 조립의 2단계(T = F)가 깨짐. 3. Ex 12.21: ±(1/√2, 1/√2), 최댓값 1/2, λ = 1/2,
  C 위에서 wᵀ∇²L w = 4 (w = (1, −1)). 4. Ex 12.19: LICQ 성립, λ* = (2/3, 5/3), C = {0}이라 2차 조건 둘 다 성립.
  5. (책에 없음) (12.85)에 x₁ − 1 ≥ −ε: x*(ε) = (1 − ε, 0), f = (1 − ε)²/2, 미분 −1 = −λ₁*‖∇c₁‖.
- ch12v3 (2026-11-21, 31장) — v2에서 바뀐 것: (a) 2쪽의 smoothness bullet을 3쪽 "Smoothness"로 분리((12.5), (12.6), (12.8) display, diamond 그림).
  (b) v2 4쪽(Example 12.1의 1차 논증)을 5–8쪽 네 장으로 확장: (12.11)–(12.13), (12.14)와 평행인 경우, (12.15)와 평행이 아닌 경우, Lagrangian (12.16)–(12.17).
  교수님 의견: "기본적이지만 중요한 내용이니 생략 없이 자세히". 7쪽의 ∇fᵀd̄ = −‖d̄‖²는 책이 Exercise 12.7로 넘긴 계산이다.
  나머지 slide는 v2와 같고 쪽 번호만 밀렸다 (숙제는 31쪽, dispatch 예제는 27쪽).
- ch12v4 (2026-11-22, 35장) — v3에서 바뀐 것. 교수님 의견 두 가지에 따랐다:
  (1) "self-contained가 아니다(12쪽에 d₂가 정의 없이 나온다)" → 결과만 적었던 곳을 계산과 함께 풀었다.
  §12.2: v3 12쪽의 표를 12–14쪽으로(Example 12.4의 tangent cone, F(x)의 두 표현 (12.9)·(12.31), (12.32)).
  Lemma 12.2: 18–20쪽 세 장(진술, (i)의 Taylor 전개, (ii)의 (12.39)–(12.42) 구성). 예전 방침("역방향 증명은 뺀다")과 달리 (ii)의 구성을 slide에 넣었다.
  학생 reading은 여전히 (i)뿐이고 (ii)는 검은 글씨 쪽수만.
  critical cone: 24–26쪽 세 장(w ∈ F에서 wᵀ∇f = Σλᵢ*wᵀ∇cᵢ ≥ 0의 부호 분해 → 정의, (12.53)–(12.55), Example 12.7).
  24쪽의 "wᵀ∇f = 0은 정확히 … 일 때"는 책이 한 방향((12.55))만 적은 것을 양방향으로 쓴 것이다.
  (2) "에센스만, 예제에 시간 쓰고 싶지 않다" → 예제를 줄였다. 뺀 것: 책에 없던 dispatch 예제(IPOPT 부호 줄 포함), Example 12.6, 12.8, 12.10.
  Example 12.5는 13쪽의 결과 한 줄로. duality는 한 장(33쪽). 남긴 예제: 12.1–12.3, 12.4, (12.32), 12.7, 12.9.
  앞으로 Nocedal 덱에서 책에 없는 예제는 요청이 없으면 넣지 않는다.
- convex optimization 선행 강의와 다른 부분(= 이 장에서 새로 가르칠 것): §12.2 tangent cone·LICQ(v4 11–15쪽), §12.4 증명 구조(18–23쪽),
  §12.5 second-order 조건(24–30쪽). KKT의 모양, complementarity, dual function, sensitivity는 선행 강의와 같아서 짧게 지나간다.
- 더 줄일 후보: Example 12.1의 네 장(5–8쪽)을 두 장으로, Example 12.3의 표(10쪽), projected Hessians(30쪽), normal cone(31쪽).
- 숙제는 v4 35쪽. 5번은 (12.85) 번호 대신 식을 직접 적었다. 답은 위와 같다.
- ch12v6 = ch12v5 (2026-11-23): v5라는 이름으로 작업 중간본이 여러 번 오갔기 때문에, 교수님 요청으로 최종본을 v6로 다시 올렸다. 두 파일의 slide 내용은 같다. 아래 "v5" 설명은 모두 v6에 해당한다.
- ch12v5 (2026-11-23, 23장) — 책 순서를 따르지 않고 "convex optimization을 아는 학생에게 달라지는 것"을 중심으로 다시 짰다. 교수님 방침:
  (a) KKT의 모양은 convex 때와 같으므로 다시 유도하지 않는다. 다른 점만 짚는다: 필요조건일 뿐이라는 것, 가정이 Slater가 아니라 LICQ라는 것.
  (b) tangent cone과 LICQ는 정의보다 "어디에 왜 쓰는가"가 중요하다. (c) Theorem 12.1은 증명하지 않는다. Farkas는 별도 slide 없이 한 단계로.
  (d) Theorem 12.5·12.6은 직관적이라 진술과 요점만. (e) 덱은 self-contained여야 한다: 책을 다시 보지 않아도 읽혀야 한다.
  구성: 문제와 표기(2) / convex 문제와의 비교표(3, 책에 없음) / Example 12.1의 maximizer(4) / active set·F(x)(5) / tangent cone(6) /
  T_Ω와 F가 둘 다 필요한 이유(7, 책에 없음) / Example 12.4(8) / F가 달라지는 두 경우 (12.31)·(12.32)(9–10) / LICQ, Lemma 12.2(11–12) /
  Theorem 12.1(13) / LICQ가 가정에 들어가는 이유 = 증명의 네 단계(14) / KKT 읽기(15) / critical cone(16) / Thm 12.5, 12.6, Example 12.9(17–19) /
  sensitivity(20) / duality(21) / 요약 표(22) / 숙제(23).
  v4에서 뺀 것: Example 12.2·12.3·12.5·12.7, smoothness, Lemma 12.2 증명 두 장, Farkas 그림과 조립 slide, (12.53) 전개, projected Hessians, normal cone, §12.6.
- 7쪽의 요지(교수님이 "책보다 낫다"고 한 설명): T_Ω는 Ω만으로 정의되고 1차까지 정확하지만 일반적으로 계산할 수 없다. F는 ∇cᵢ로 계산되는 선형 조건이라
  Farkas로 multiplier를 얻을 수 있지만 방향이 더 들어갈 수 있다(항상 T_Ω ⊂ F). 최적성은 T_Ω로 진술되고 multiplier는 F에서 나오므로 둘이 같아야 하고, 그 보증이 LICQ다.
  책은 p. 315에서 "선형화가 feasible set의 기하를 담아야 한다"고만 하고 계산 가능성 대비는 하지 않는다. F가 틀리는 것은 퇴화된 경우((12.31), (12.32))뿐이다.
- self-contained 작성 규칙 (2026-11-23, 교수님 지적에서 나온 것. 앞으로 Nocedal 덱 전체에 적용):
  정의나 식을 번호로만 부르지 않는다 — "Definition 12.3" 대신 그 조건을 한 줄로 다시 적는다. 정리 block 안의 번호는 책 문구대로 둔다.
  점을 대입하는 단계를 건너뛰지 않는다 — ∇c₁(x) = (2x₁, 2x₂)ᵀ = (−2√2, 0)ᵀ처럼 일반식과 대입값을 둘 다 적는다.
  기호는 쓰기 전에 정의한다(d = (d₁, d₂)ᵀ 등). 예제의 λ* 값은 어느 식에서 나오는지 적는다.
- v5 숙제(23쪽)와 답: 1. Exercise 12.14 (12.17은 답이 15쪽에 들어가서 교체): α ≥ 0이면 x = 0, λ = 0; α < 0이면 x = −αa/‖a‖², λ = −α/‖a‖².
  2. (책에 없음) (12.32), f = x₁: 유일한 feasible point라 해; ∇f = (1, 0)은 (0, 2), (0, −1)의 조합이 아님; 14쪽 네 단계 중 2단계(T_Ω = F)가 깨지고 d = (−1, 0) ∈ F에서 ∇fᵀd < 0.
  3. Ex 12.21, 4. Ex 12.19, 5. (책에 없음) sensitivity — 답은 위와 같다.
- 11/24 수업 (Ch. 12 첫 회, 66분): v6의 2–11쪽(LICQ 정의)까지 진행. 목요일(11/26)에 12쪽부터 끝까지 할 계획이라 Ch. 12는 두 회가 된다.
  수업에서 tangent cone을 "경계에서는 접선"이라고 설명했다(전사 42:31–42:59, 52:50–53:07, 55:37–55:51). 틀린 설명이다:
  부등식 제약의 경계에서 tangent cone과 F(x)는 접선과 안쪽 방향을 합친 half-space다. 안쪽 방향(∇cᵀd > 0)에서 ∇fᵀd ≥ 0이 λ ≥ 0을 만든다.
  접선만 남는 것은 등식 제약의 tangent cone, 그리고 λ* > 0일 때의 critical cone이다.
  원인의 일부는 덱: v6에는 tangent cone 계산 예가 원(등식) 하나뿐이었다(Example 12.5를 뺐음). 11/26 수업 첫머리에 v7 9쪽으로 정정한다.
  그 밖에 수업에서 어긋난 것(교수님이 알아서 처리하기로 함): active set을 "점들의 집합"이라고 함(index의 집합이 맞다);
  binding을 active와 같은 말로 씀(이 책 Definition 12.8에서는 λ* > 0인 strongly active만 binding).
- ch12v7 (2026-11-24, 24장) — v6에서 바뀐 것 세 가지뿐: (a) 9쪽 추가, Example 12.5: disk (12.18)의 경계점 (−√2, 0)에서 T_Ω = F = {d | d₁ ≥ 0}.
  "원(등식)은 접선, disk(부등식)는 half-space, 안쪽 방향이 λᵢ ≥ 0의 출처". (b) Theorem 12.5(18쪽)의 이유 문장을 귀류법으로 명시
  ("wᵀ∇²L w < 0이면 f(zₖ) < f(x*), local solution에 모순"). (c) 숙제 3번 교체.
- Example 12.9 애니메이션 (2026-11-26): `Nocedal/ch12_example12_9.mp4` (12초, 960×540, matplotlib). 곡면 f = −0.1(x₁ − 4)² + x₂², 원 안쪽은 뚫음,
  회색 원기둥 = 제약 경계, 검은 곡선 = 경계 위의 f, 빨간 점 = x* = (1, 0). 세 구간: 카메라 회전 / 점이 경계를 따라 x* 좌우로 이동(x*에서 최소) /
  점이 x₂ = 0을 따라 바깥으로(saddle x₁ = 4까지 올랐다가 x₁ > 7에서 f(x*) = −0.9 아래로: local이지만 global 아님).
  경계 원 위의 최저점은 (−1, 0)(f = −2.5)이지만 λ = −1/2 < 0이라 KKT 점이 아니다. Pages 첫 화면 목록은 PDF만 보여 주므로 영상은 주소로 직접 연다.
- v7 숙제(24쪽) 3번과 답 (책에 없음, Exercise 12.21 대신): f = x₁ + x₂. (a) 2 − x₁² − x₂² ≥ 0에서 (1, 1)은 λ₁ = −1/2로 (12.34d) 위반
  (책의 Example 12.2와 같은 문제; (−1, −1)은 λ₁ = 1/2로 KKT 만족). (b) x₁² + x₂² − 2 ≥ 0에서 (1, 1)은 λ₁ = 1/2로 KKT 만족이지만 local solution이 아니다:
  원 위에서 f = 2 sin(θ + π/4)가 θ = π/4에서 최대; ∇²L = −I, critical cone의 w = (1, −1)에서 wᵀ∇²L w = −2 < 0. 1, 2, 4, 5번은 v5와 같다.
- ch12v8 (2026-11-26, 25장) — v7에서 바뀐 것 두 가지뿐: (a) 21쪽 추가, "Example 12.9: the picture" (Figure not in the book.): f의 contour(쌍곡선),
  회색 unit disk(infeasible), x* = (1, 0)을 지나는 contour f = −0.9, critical cone, ∇f. 원 위에서 f = −0.9 + 0.7θ² + …, 0.7 = ½wᵀ∇²L w (w = (0, 1)).
  문제는 unbounded below (x₂ = 0, x₁ → ∞에서 f → −∞)이고 x*는 local solution일 뿐이다. (b) 12쪽에 "The LICQ makes the two sets identical (Lemma 12.2)." 한 문장 추가
  (본문은 "similar", 표는 "same"이던 불일치 해소).
- 11/25–26 교수님과 정리한 것 (수업에서 말로): Ω는 점의 집합, T_Ω(x*)·F(x*)·C(x*, λ*)는 x*에서의 방향 d의 집합 — 그림에서 x* + d로 그려서 섞인다.
  T_Ω는 convex가 아닐 수 있다(F와 C는 항상 convex). weakly active 제약은 빼도 KKT 점은 그대로지만 minimizer 여부는 second-order에 달려 있다(min x³ s.t. x ≥ 0).
  Wolfe dual (12.88)은 "convex이면 Lagrange dual과 같다" 한 문장으로 한다.

### Ch. 19 — 최신은 ch19v4 (2026-11-29)
- Ch. 15에서 Ch. 19가 쓰는 부분을 포함해서 `ch19v2`를 새로 만든다. 수업은 Ch. 12 → 19로 바로 가므로 그 부분을 19 덱 안에 넣는다.
- Ch. 19 본문이 참조하는 Ch. 15 부분 (책 본문 대조로 확인):
  - §15.2 Example 15.1: inequality 문제의 active set 결정이 combinatorial하다는 것. §19.1이 interior-point를 쓰는 이유로 이 예를 든다.
  - §15.4 merit function (ℓ₁ exact merit)과 filter, restoration phase. §19.3–19.4 step acceptance와 §19.7 이 직접 참조한다.
  - §15.5 Maratos effect, §15.6 second-order correction과 nonmonotone 기법. §19.4가 merit function이 Maratos effect를 일으킬 때 쓰라고 한다.
- IPOPT는 filter line search, second-order correction, restoration phase를 쓴다. 기말 프로젝트에서 IPOPT log를 해석하려면 이 부분이 필요하다.
- Ch. 19가 Ch. 16, 18에서 가져오는 것도 있다: KKT matrix와 symmetric indefinite factorization (16.7), (16.12),
  Hessian 수정·inertia, damped BFGS (18.14)–(18.15), penalty parameter ν 갱신. 덱에서는 결과만 한 줄씩 서술한다.
- 형식은 `src/`의 가장 최근 덱(ch12v8) 서식, 30장 안팎. 기존 ch19.pdf는 지우지 않는다. (예전 기록의 "ch05v3 서식"은 옛 내용이다.)
- (2026-11-26) LICQ가 깨질 때의 결과는 Ch. 12에서 다루지 않고 ch19v2의 KKT matrix 슬라이드에서 말한다:
  LICQ 실패 ⇔ active constraint Jacobian이 rank-deficient → multiplier가 유일하지 않음 → KKT matrix singular → IPOPT의 δ_c 보정.
  Theorem 12.6의 조건(null space 위에서 ∇²L positive definite)이 inertia 조건 (n, m, 0)과 같다는 것도 그 자리에서 연결한다.
- (2026-11-26) "교수님이 §19.1을 먼저 읽으신 뒤 시작"은 같은 날 바뀌었다: 읽지 않고 바로 시작한다. 덱만 읽고 이해되어야 한다.
  건너뛴 장의 도구(merit function, filter, inertia, slack s, fraction-to-boundary)는 처음 나오는 자리에 정의를 한두 줄 둔다.
- Lemma 16.3 (§16.2)을 inertia 슬라이드에 넣는다: inertia(K) = inertia(ZᵀGZ) + (m, m, 0).
  (책 p. 574가 "Lemma 16.3"이라고 부르는 것은 p. 454의 Theorem 16.3이다. 덱은 Theorem 16.3으로 쓴다.)
  §19.3이 inertia correction의 근거로 인용하고, IPOPT가 factorization에서 inertia를 보고 δ를 더하는 이유다.
  Inertia를 LDLᵀ에서 읽는 것은 §3.4와 Appendix A(Bunch–Kaufman)로 이미 수업 범위다.
- 책 안에서 IPOPT가 쓰지만 수업 밖인 나머지 (넣지 않고 언급만):
  §14.2 Mehrotra predictor-corrector (`mu_strategy adaptive`일 때만), (18.14)–(18.15) damped BFGS (L-BFGS 옵션일 때만),
  (18.12) elastic mode·§17.2 ℓ₁ penalty (IPOPT restoration phase가 푸는 문제와 비슷한 형태).
- 위 Ch. 15 부분과 Lemma 16.3을 넣으면 IPOPT 기본 설정의 log는 책 내용으로 설명된다.
- 전제 (2026-11-26, 교수님): 학생이 아는 것은 Ch. 1–7과 12다 (교수님이 든 범위에 Ch. 10은 없다). ch19v3는 이 전제로 점검했다.
  앞 장 덱에서 확인한 것: ch03 23–24쪽이 Algorithm 3.3(τI + Cholesky)과 "LBLᵀ가 inertia를 알려 준다"는 한 문장을 다뤘다.
  ch12v8 16쪽이 "LICQ이면 λ*가 유일, 아니면 여러 개이거나 없다"를 다뤘다.
  어느 덱에도 없어서 ch19v3 안에서 정의한 것: null space와 Z, KKT matrix, 연립방정식 F(v) = 0의 Newton method(Ch. 11),
  미분 불가능한 φ의 directional derivative, merit function·exact·filter·restoration phase·Maratos effect·second-order correction(Ch. 15),
  inertia와 Theorem 16.3(Ch. 16), damped BFGS(Ch. 18, 한 줄), Algorithm B.1(Appendix B).
  결과만 인용하고 넘어간 것: Theorem 17.3(ℓ₁ merit의 μ*), (18.36)의 ν 갱신, restoration phase가 푸는 문제(Ch. 17), Mehrotra predictor(§14.2).
- 쪽수: Ch. 19에서도 인쇄 쪽수 = PDF 쪽수 − 19 (p. 563 = PDF 582쪽으로 확인).
- 책의 어긋난 참조 두 곳: p. 574의 "Lemma 16.3"은 Theorem 16.3(p. 454). p. 577의 "Maratos effect (see Section 15.4)"는 §15.5(p. 440).
- ch19v2 (2026-11-26, 34장, repo에 없음): Opus 5.5가 만든 초안. 교수님이 "다시 점검, Ch. 1–7·12 지식으로 되는지"를 요청해 v3로 고쳤다.
- ch19v3 (2026-11-26, 34장) 구성: 표지(1) / Example 15.1(2) / (19.1)과 표기(3) / convex 문제와 비교(4, 책에 없음) /
  (19.1)의 KKT와 perturbation (19.2)(5) / barrier problem (19.4), central path(6) / Newton step (19.6)(7) / fraction to the boundary(8) /
  Algorithm 19.1(9) / Theorem 19.1(10) / 대칭형 (19.12)(11) / 축소형 (19.15)·(19.16)과 LBLᵀ(12) /
  Newton step이 descent가 아닐 수 있음: quadratic model과 (19.23)(13) / inertia, Theorem 16.3, (19.24)(14) / Theorem 12.6이 같은 조건(15) /
  LICQ 실패 → KKT matrix singular(16) / (19.25)(17) / Algorithm B.1(18) / μ 갱신(19) / ℓ₁ merit function(20) / filter(21) / restoration phase(22) /
  barrier problem의 merit·filter (19.26)–(19.28)(23) / Algorithm 19.2(24) / Maratos effect, Example 15.4(25) / second-order correction(26) /
  Example 19.2(27) / 국소 수렴 (19.58)(28) / IPOPT와 이 장(29) / IPOPT 기본값(30) / log의 열(31) / log의 문자와 exit 메시지(32) /
  안 다룬 장(33) / 숙제(34).
- v2 → v3에서 고친 것.
  틀렸거나 부정확했던 곳: (a) 12쪽 "p_s는 row 2, p_z는 row 4로 소거" → (19.12)의 row 2, (19.15)의 마지막 row. "(19.15)도 KKT matrix 꼴"이라고 한 것은
  (19.12)와 (19.16)만 해당((19.15)는 오른쪽 아래가 −Σ⁻¹). (b) 16쪽 "iterate에서 singular는 A_E의 rank 부족에서만 온다" → A의 rank에 한한 말로 고침
  (ZᵀGZ가 singular여도 singular다). (c) 숙제 4번 "inertia (2,1,0)을 주는 가장 작은 δ"는 존재하지 않는다(δ > 1) → 문제를 바꿈.
  (d) 30쪽 δ_w 증가 규칙을 IPOPT 옵션 문서대로 다시 씀. (e) Definition 15.1에서 "μ* > 0가 존재하여"가 빠져 있었음.
  (f) 9쪽 Read 쪽수 568 → 567–568((19.10)은 p. 567). (g) 4쪽 비교표가 정의 전의 용어(inertia, δI, γI, SOC)를 썼음 → 말로 풀어 씀.
  self-contained로 보강한 곳: 5쪽에 s ≥ 0의 multiplier w에서 z ≥ 0, sᵢzᵢ = 0이 나오는 유도 / 7쪽에 F(v) = 0의 Newton method 한 줄 /
  13쪽에 (19.12)가 quadratic model (19.31a)–(19.31c)(r = 0)의 KKT system이라는 것 / 14쪽에 Z와 null space 정의 / 20쪽에 directional derivative 정의와
  "(15.29)는 (3.4)에서 ∇fᵀp를 D로 바꾼 것" / 23쪽에 damped BFGS 한 줄 / 26쪽에 c와 A_k가 무엇인지 / 28쪽에 δ·β·θ 기호 충돌 주의 /
  8쪽에 Boyd barrier method와의 차이(t = 1/μ, strictly feasible x₀가 필요 없음) / 33쪽에 Ch. 10 추가.
  순서: "동기 먼저" 규칙에 맞춰 13쪽(descent가 아닐 수 있음)을 inertia 정리 앞으로 옮김 (v2는 정리가 먼저였다).
- 책과 다르게 처리한 곳 (v3): (19.6)과 (19.12)는 폭 때문에 식 번호를 앞 문장에 붙임. Algorithm 19.1·19.2는 두 줄을 한 줄로 합친 곳이 있음(내용은 같음).
  (19.9b)는 "α_z^max도 같은 식"으로 줄임. 15쪽(Theorem 12.6 ⟺ inertia (n, |A(x*)|, 0))과 16쪽의 null vector (0, v) 논증은 책에 없는 조합이라 (Not in the book.).
  16쪽 마지막 항목(active inequality의 gradient가 종속이면 (19.15)가 singular 행렬에 가까워짐)도 책에 없다.
- IPOPT 관련 내용의 출처 (29–32쪽, 전부 (Not in the book.)): IPOPT 문서의 Output·Options 쪽, Wächter & Biegler (2006, 책의 [301]).
  확인한 것: log 열 이름과 뜻, alpha_pr 뒤 문자(f/F/h/H/R/w), exit 메시지, Lagrangian이 f + c(x)ᵀλ(책 (19.7)과 λ 부호 반대),
  μ₀ = 0.1, μ⁺ = max{ε_tol/10, min{0.2μ, μ^1.5}}, inner test E ≤ 10μ, τ = max{0.99, 1 − μ}, δ_w 첫 시도 10⁻⁴(또는 직전 값의 1/3), 증가 배수 100(처음)·8(이후),
  δ_c = 10⁻⁸μ^{1/4}, max_soc = 4, tol = 10⁻⁸. 대응: δ_w = 책의 δ, δ_c = 책의 γ. IPOPT가 factor하는 것은 (19.16) 꼴이고 요구 inertia는 (n, m, 0).
  문서에서 확인하지 못해 넣지 않은 것: 끝에 나오는 요약 줄(Dual infeasibility, Complementarity, Overall NLP error)의 정의.
  Ch. 12 메모의 "IPOPT의 Lagrangian은 f + λᵀg" 부호는 위 논문 식 (10)으로 확인됐다.
- v3 숙제(34쪽)와 답: 1. Exercise 19.1(a): (19.1)에서 s ≥ 0의 multiplier를 w라 하면 ∇ₛ: z − w = 0이라 z ≥ 0, sᵢzᵢ = 0. (x, s = c_I(x), y, z) ↔ (x, λ_E = y, λ_I = z).
  2. Exercise 19.5(b): Σ = S⁻¹Z는 active(sᵢ → 0, zᵢ → zᵢ* > 0)에서 ∞, inactive(zᵢ → 0)에서 0. Σ = μS⁻²도 active에서 sᵢ ≈ μ/zᵢ*라 zᵢ*²/μ → ∞, inactive에서 μ/sᵢ*² → 0.
  3. Exercise 19.12(c): x(μ) = [(1 + 2μ) − √(1 + 4μ²)]/2, μ → 0에서 0 (x(μ) ≈ μ).
  4. (책에 없음) (a) K(0)의 inertia는 (1, 2, 0). δ > 1이면 (2, 1, 0), δ = 1이면 (1, 1, 1)로 singular. Z = (0, 1)ᵀ, Zᵀ(G + δI)Z = δ − 1.
  (b) 10⁻⁴, 10⁻³, 10⁻², 10⁻¹, 1이 모두 실패하고 δ = 10을 돌려준다 (lg(rg) = 1.0).
  5. Exercise 19.11(c): p = (p_x, p_s₁, p_s₂, p_z₁, p_z₂) = (0.7, −0.8, −2.8, −0.2, 1.8). α_s^max = 1/2.8 ≈ 0.357(s₂가 0), α_z^max = 1.
  새 점 x = −1.75, s = (0.714, 0), x² − s₁ − 1 = 1.348 ≥ 0이라 (19.54) 안이다.
- 회차 제안 (v3 쪽 번호, 교수님이 2–3회로 끝낼 경우): 3회면 1–12쪽 / 13–24쪽 / 25–34쪽(+ 실제 log 읽기). 2회면 1–18쪽 / 19–34쪽.
- ch19v4 (2026-11-29, 35장): 교수님 질문 "16장을 건너뛰고 12장에서 19장으로 바로 가는 것이 말이 되나"에서 나온 수정.
  확인한 것: §19.1–19.4가 16장을 인용하는 곳은 (16.7), (16.12), "Lemma 16.3" 세 군데뿐이고 셋 다 덱에 있다.
  16장의 나머지 인용(Section 16.3, Algorithm 16.2: projected CG)은 덱이 다루지 않는 §19.5에 있다. 16장 본체(§16.4 이후, p. 463–: active-set method,
  gradient projection, QP용 interior-point)는 19장이 쓰지 않는다. 19장이 가장 많이 인용하는 장은 18장이고 그 다음이 15장이다.
  약점은 학생이 KKT system을 가장 단순한 꼴로 본 적 없이 (19.6)의 4-block 행렬로 처음 만난다는 것이었다.
  그래서 7쪽에 "First the simplest case: an equality-constrained QP" 한 장을 넣었다: (16.3) ⟹ (16.4), KKT matrix (16.7), reduced Hessian ZᵀGZ,
  Lemma 16.1과 Theorem 16.2(결과만, Read: pp. 451–454), ZᵀGZ에 음의 eigenvalue가 있으면 stationary point일 뿐(p. 454), 제약이 없으면 Chapter 3의 Newton system.
  함께 고친 곳: 8쪽(v3의 7쪽)에 "(19.6)의 1·3번 row와 column만 보면 (16.4)의 행렬에서 G를 ∇²L로 바꾼 것" 한 줄.
  13쪽(v3의 12쪽)은 KKT matrix를 (16.7)로 가리킨다. 14쪽(v3의 13쪽)은 "(19.12)는 quadratic model의 KKT system (16.4)", "Theorem 16.2에 의해 minimizer"로 고쳤다.
  34쪽 표의 16장 줄은 "§16.1–16.2 are in this deck".
  쪽 번호: v3의 7쪽 이후가 v4에서 하나씩 밀린다(숙제는 35쪽). 위의 v3 구성·IPOPT 출처·숙제 답에 적힌 쪽 번호는 v3 기준이다. 숙제 문제와 답은 v3와 같다.
  책과 다르게 처리한 곳: (16.3a)·(16.3b)를 한 줄로 쓰고 q(x) 기호를 뺐다. 책은 KKT matrix (16.7)을 (16.5)(미지수가 (−p, λ*))에서 도입하는데,
  덱은 "(16.4)에서 −λ*를 미지수로 두면 대칭"이라고 썼다(같은 행렬이다).
  회차 제안 (v4 쪽 번호): 3회면 1–13쪽 / 14–25쪽 / 26–35쪽(+ 실제 log 읽기). 2회면 1–19쪽 / 20–35쪽.
- ch19map, ch19map-overview (2026-12-04, 각 1장, `.tex`는 `src/`): 덱이 아니라 한 장짜리 지도다. 덱 버전 번호와 무관하고, 덱은 ch19v4 그대로다.
  교수님 요청(12/4): 어느 블록이 어디에 쓰이는지 보여 주는 큰 그림이 필요하다. 혼동하기 쉬운 것을 모두 넣고, 식과 식 이름이 화살표로 이어지는 도식으로 만든다.
  이어서, 정보가 많으니 더 높은 수준의 개략도도 만들고 자세한 것은 책과 덱에서 찾게 하라고 했다.
  ch19map (46 × 25.875 cm, 16:9): 맨 윗줄에 문제 (19.1)과 loop(inner test, μ 감소, stopping test).
  파란 줄 View 1(equations): (19.2) → KKT system (19.12) → fraction to the boundary (19.9) → new iterate (19.28). 이 줄과 loop만이면 Algorithm 19.1.
  초록 줄 View 2(minimization): barrier problem (19.4) → inertia (19.23)–(19.25) → step acceptance (19.26) 또는 filter (15.33) →
  second-order correction (15.36) → backtracking (19.27) → restoration phase.
  검은 번호 1–8은 아래 판서 목록의 번호다. 빨간 글씨는 혼동하기 쉬운 지점(KKT conditions와 KKT system, perturb와 relax, "interior"는 s, z > 0,
  μ와 ν, (19.9)는 acceptance test가 아님, filter는 저장된 모든 pair와 비교, second-order correction은 backtracking 전), 회색은 IPOPT log 열과 문자(Not in the book).
  ch19map-overview (28 × 15.75 cm, 16:9): 같은 배치와 색. 상자마다 이름, 식 번호, 역할 한 줄, 책 쪽수, ch19v4 slide 번호만 있고 식은 없다.
  덱 쪽 번호가 바뀌면(새 버전) overview의 slide 번호를 고쳐야 한다.
  책과 다르게 처리한 곳: A_E, A_I, c_E, c_I, ∇f의 인자 (x)를 생략했다(범례에 정의). second-order correction, restoration phase, filter는
  Algorithm 19.2에 없어서 Ch. 15에서 가져와 흐름에 넣고 "From Chapter 15"로 표시했다. KKT system 크기 n+2m+l, n+m+l, n+l은 책에 인쇄된 수가 아니라 미지수 개수다.
  서식: ch19v4와 같은 beamer preamble에 `\geometry`로 종이 크기만 바꿨다. ch19map은 본문 10.95pt·작은 글씨 10pt지만 종이가 커서 프로젝터로는 상자 제목 정도만 읽힌다. 화면에 띄울 때는 overview를 쓴다.
- 12/8 판서 목록 (교수님과 정한 순서, 지도의 번호와 같다. 대괄호는 IPOPT log):
  1. KKT system을 풀어 p를 구한다. factorization에서 inertia를 읽고, 틀리면 inertia correction 후 다시 푼다 [lg(rg)].
  2. Fraction to the boundary로 α^max를 정한다(s, z > 0 유지). 3. 첫 trial point를 merit function 또는 filter로 검사한다 [f, h].
  4. 거부되면 second-order correction [F, H]. 5. 또 거부되면 p 방향으로 backtracking [ls]. 6. α < α_min이면 restoration phase [R, r].
  7. inner test를 만족하면 μ를 줄인다 [lg(mu)]. 8. KKT error ≤ tol이면 멈춘다 [inf_pr, inf_du].
  alpha_pr, alpha_du는 실제로 쓴 step length라서 2번이 아니라 new iterate (19.28)에 붙는다.
- 수업 진행: 12/1 1–13쪽, 12/3 14–27쪽(16·17쪽은 건너뜀). 12/8에 전 과정을 판서로 다시 정리하고 28–33쪽과 IPOPT 사용 30분.
- 교수님 지시(12/1): 덱 버전을 임의로 올리지 않는다. 덱의 빈틈은 지적만 하고 수업 중 말로 보완한다. 새 버전은 요청이 있을 때만 만든다.
  ch19v4에서 교수님이 찾은 것 (다음 버전을 요청받으면 반영):
  2쪽에 제약 번호 1, 2, 3과 working set W의 정의가 없다. Z가 diag(z)(3쪽)와 null-space basis(7·15쪽) 두 뜻으로 쓰인다.
  8쪽 "F is the left side of (19.2)"가 모호하다. 13쪽 "whenever A has a row"는 A가 full row rank일 때의 서술이고, "still gives an accurate step"은 책의 "usually accurate"보다 강하다.
  14쪽은 "(19.12)가 quadratic model의 KKT system"임을 유도 없이 말한다(§18.1 pp. 531–532의 (18.7)–(18.9), λ_{k+1} = λ_k + p_λ).
  25쪽(§19.4) 위 section 이름이 §19.3으로 나온다. 덱은 책과 달리 nonconvexity를 updating μ보다 앞에 둔다(이유를 적어 두지 않았다).
- Optimiseus Map - Golden Path (2026-12-08): `Nocedal/Optimiseus Map - Golden Path.jpg`, 만드는 script는 `src/Optimiseus Map - Golden Path.py`.
  원본 `Optimiseus Map.jpg`는 그대로 두고, 그 위에 이타카로 가는 최단 경로를 금색으로 그린 판이다.
  교수님 생각(12/7): Ch. 3(Armijo backtracking, Newton)과 Ch. 12(KKT)만 하고 Ch. 19로 가는 숏코스가 있었다. Wolfe conditions도 필요 없다.
  경로: ② Troy (Ch. 3) → ⑧ The Underworld (Ch. 12) → ⑦ Scylla & Charybdis (merit function) → ⑨ Ithaca (Ch. 19). 출발은 ②로 한다(교수님 지시).
  완전한 직행은 아니다. ⑦ 자리에서 §15.4–15.6, §16.1(Theorem 16.2, 16.3, pp. 451–454), §18.3의 merit function 부분(Theorem 18.2, pp. 540–543)이 필요하다.
  ⑧ → ⑦ → ⑨ 구간은 원래 빨간 화살표를 금색으로 바꿔 칠했고, 네 정거장 번호에 금색 고리를 둘렀다.
  Sirens를 지난 자리에 "Untied, on deck: Shampoo · SOAP · Muon" 표를 넣었다(11월 학생 발표 수업). 실제 순서는 Ch. 7과 Ch. 12 사이였지만 ⑥ 아래 배 주변에는 자리가 없다.
  v2 (2026-12-08, `Optimiseus Map - Golden Path v2.jpg`, script `src/Optimiseus Map - Golden Path v2.py`): 맨 아래 카드 1, 2, 7, 8, 9를 금색으로 표시했다(교수님 요청).
  그에 맞춰 지도 위 ① 번호에도 금색 고리를 두르고 범례를 "Ch. 2, 3 → Ch. 12 → merit function → Ch. 19"로 바꿨다. 경로 선은 그대로 ②에서 출발한다. 첫 판은 보관.
- Example 19.2를 IPOPT 3.14.19로 돌린 결과 (2026-12-07, 덱 28쪽 설명에 필요):
  기본 방법 (19.6)–(19.9)은 책대로 (−β, 0, 0)에서 멈춘다(x = −2, s = (1, 1)에서 6 iteration 만에 α_s < 1e-8, β = 1.541).
  IPOPT는 처음 네 iteration에 같은 현상을 보인 뒤(alpha_pr 0.34 → 0.12 → 0.0059 → 0.00073) restoration phase로 넘어가지만, 해 x = 1이 아니라
  (−1, 0, 0)에서 "Converged to a point of local infeasibility"로 끝난다(16 iteration). 그 점이 constraint violation의 local minimizer이기 때문이다
  (s = 0에서 violation은 −1 < x < 1 구간에서 1.5 − x − x²).
  그래서 "IPOPT는 Example 19.2를 푼다"고 말하면 틀린다. restoration은 violation의 stationary point도 아닌 점에서 멈추는 일을 막을 뿐이다.
  x ≥ 0.5에서 시작하면 풀린다. 왼쪽이라도 s₁이 충분히 크면 풀린다(x = −2, s₁ = 20). monotone·adaptive, slack 형태·부등식 형태 모두 같은 결과.


### Ch. 16, 18 (수업 범위 밖, FREEDOM용)
- QP/SQP는 강의용이 아니라 필요하면 FREEDOM을 위해 공부한다.
- 읽을 곳: §16.1 (equality-constrained QP), §18.1–18.3 (local SQP, Lagrangian Hessian, quasi-Newton, damped BFGS).
- 요점: QP의 Hessian은 ∇²f가 아니라 ∇²ₓₓL이어야 한다. ∇²ₓₓL은 해에서도 indefinite일 수 있다.
  Merit function, filter, Maratos effect는 NN 초기값이 나쁠 때 필요해지면 본다.

## 직접 구현

- 9월 2일 권고: Wolfe line search를 포함한 BFGS (~100줄)를 교수님이 직접 짠다.
  Rosenbrock에서 Wolfe를 켜고 끄며 s_kᵀy_k > 0이 깨지는 것을 본다. 코드는 Claude에게 짜게 하지 않는다.
- Ch. 6 수업(10월 13일) 전에 하면 HW6와 같은 내용이라 바로 수업에 쓸 수 있다.
