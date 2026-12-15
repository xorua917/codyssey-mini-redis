# 자료구조 동작 확인

프로젝트 폴더에서 아래 명령을 실행했습니다. 코드 블록은 각 명령의 표준 출력 원문입니다.

## 이중 연결 리스트

`python -X utf8 -m tests.evidence linked-list`

<!-- evidence:linked-list:start -->

```text
여름 삭제 · 앞에서부터: 봄 가을 겨울
여름 삭제 · 뒤에서부터: 겨울 가을 봄
가을을 맨 앞으로 이동 · 앞에서부터: 가을 봄 겨울
가을을 맨 앞으로 이동 · 뒤에서부터: 겨울 봄 가을
```

<!-- evidence:linked-list:end -->

대상 노드의 `prev`와 `next`가 이미 있으므로 이웃의 연결 두 곳을 갱신할 수 있습니다. 양 끝의 노드를 처리할 때는 머리나 꼬리 참조를 바꿉니다. 노드가 주어지면 삽입·삭제·이동은 O(1)입니다.

## 같은 버킷의 키와 삭제

`python -X utf8 -m tests.evidence collision`

<!-- evidence:collision:start -->

```text
버킷 8개 · 저장 2개
a → 버킷 1 · 조회 apple
i → 버킷 1 · 조회 iris
a 삭제 후 · 존재 a=0 · i 조회 iris
```

<!-- evidence:collision:end -->

## 버킷 확장과 전체 조회

`python -X utf8 -m tests.evidence resize`

<!-- evidence:resize:start -->

```text
확장 전 · 버킷 8개 · 저장 6개 · 로드 팩터 0.750
확장 후 · 버킷 16개 · 저장 7개 · 로드 팩터 0.438
전체 조회 · pen=red, paper=white, ink=navy, desk=oak, book=blue, clip=silver, tape=yellow
```

<!-- evidence:resize:end -->

## 최소 힙

`python -X utf8 -m tests.evidence heap`

<!-- evidence:heap:start -->

```text
삽입 · 7:분류, 3:정리, 12:공유, 1:확인, 5:검토
최소 확인 · 1:확인 · 현재 5개
모두 제거 · 1:확인, 3:정리, 5:검토, 7:분류, 12:공유
```

<!-- evidence:heap:end -->

## 해시 설계와 연산 비용

`_key_digest()`는 각 문자 앞에서 누적값에 131을 곱한 뒤 코드 포인트를 더합니다. 앞 문자가 뒤 문자에 영향을 주도록 순서대로 읽고, 64비트 범위로 제한한 다음 상위 32비트를 하위 쪽에 XOR합니다. 버킷 인덱스는 그 결과를 버킷 수로 나눈 나머지입니다.

`a`와 `i`는 버킷 8개에서 둘 다 인덱스 1에 놓입니다. 버킷의 첫 노드부터 `next`를 따라가며 해시 값과 키 원문을 함께 비교하므로 각 값을 구별합니다. 연결을 끊어 하나를 지워도 남은 키는 조회됩니다. 확장할 때는 새 배열을 만들고 노드에 보관한 해시 값으로 인덱스를 다시 구합니다. [해시맵 구현](../hash_map.py)

`m`은 입력 키의 길이, `c`는 대상 체인의 길이, `n`은 전체 키 수, `b`는 버킷 수입니다.

| 연산 | 시간 복잡도 |
| --- | --- |
| 저장 `SET` | 분산이 고르면 평균·상각 O(m + 1). 최악의 체인 탐색은 O(m + c(m + 1))이며, 확장하는 삽입에는 O(b + n)이 추가됩니다. |
| 조회 `GET` · `EXISTS` | 평균 O(m + 1). 최악에는 같은 해시 값을 가진 후보마다 키 문자열을 비교하므로 O(m + c(m + 1))입니다. |
| 삭제 `DEL` | 평균 O(m + 1). 최악 탐색 비용은 O(m + c(m + 1))이고, 찾은 노드의 연결 갱신은 O(1)입니다. |
| 버킷 확장 | O(b + n). 새 버킷을 할당하고 각 기존 노드를 한 번씩 옮깁니다. |
| 전체 키 `KEYS` | 버킷과 노드 순회 O(b + n). CLI에서 문자열을 출력하는 데는 출력 길이만큼의 시간이 추가됩니다. |

**AI 도움 기록** Codex를 사용해 구현 초안과 테스트·문서를 작성하고, 이 PC에서 실행한 출력을 기록했습니다.

[README](../README.md) · [보너스 검증](bonuses.md)
