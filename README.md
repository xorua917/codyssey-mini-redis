# 메모리 키 저장소

직접 만든 해시맵에 문자열을 저장하고 `mini-redis>` 프롬프트에서 찾는 코디세이 자료구조 미션입니다.

**Python 3.10+ · 표준 라이브러리 · 이중 연결 리스트 · 체이닝 해시맵 · 최소 힙**

<!-- codyssey:toc:start -->
[빠른 시작](#빠른-시작) · [명령어](#명령어) · [실행 기록](#실행-기록) · [보너스 과제](#보너스-과제) · [테스트](#테스트)
<!-- codyssey:toc:end -->

## 빠른 시작

프로젝트 폴더에서 실행합니다.

```text
python main.py
```

`mini-redis>`가 표시되면 아래를 한 줄씩 입력합니다. 이 예시에서 `GET`은 `"Seoul"`을 출력합니다.

```text
SET station Seoul
GET station
quit
```

Windows에서 Python Launcher를 쓰는 경우 `py -3 main.py`, macOS와 Linux에서 `python3`를 쓰는 경우 `python3 main.py`로 실행할 수 있습니다. 데이터는 현재 프로세스의 메모리에 저장됩니다.

## 명령어

| 명령 | 응답 |
| --- | --- |
| `SET key value` | `OK`. 기존 키를 다시 저장하면 값만 갱신합니다. |
| `GET key` | 인용된 문자열 또는 `(nil)` |
| `DEL key` | 삭제 성공 `(integer) 1`, 대상 없음 `(integer) 0` |
| `EXISTS key` | 키가 있으면 `(integer) 1`, 없으면 `(integer) 0` |
| `DBSIZE` | 전체 키 개수 `(integer) N` |
| `KEYS` | 버킷 순서대로 `N. "키"`. 빈 저장소에서는 `(empty array)`. |

명령어는 대소문자를 구분하지 않습니다. 키는 공백 없는 문자열입니다. 값에 공백을 넣으려면 `SET station "Seoul Central"`처럼 한 쌍의 큰따옴표로 감쌉니다. `exit` 또는 `quit`으로 종료합니다.

```text
(error) ERR unknown command 'LoOkUp'
(error) ERR wrong number of arguments for 'GeT' command
```

## 실행 기록

| 제출 자료 | 검증 내용 |
| --- | --- |
| [명령행 실행 기록](docs/run.md) | 필수 명령어 6개, 두 오류 형식, 입력과 표준 출력 원문 |
| [자료구조 동작 확인](docs/verification.md) | 양방향 순회, 충돌 중 한 키 삭제, 버킷 8개에서 16개로 확장, 힙의 오름차순 제거, 해시 설계와 복잡도 |

`main.py`는 문자열 입력을 파싱하고 [HashMap](hash_map.py)으로 저장·조회합니다. [LinkedList](linked_list.py)는 노드의 앞뒤 연결을 바꾸고, [MinHeap](min_heap.py)은 부모와 자식 인덱스를 이용해 최솟값을 관리합니다. 세 자료구조의 검증 명령은 동작 확인 문서에 나와 있습니다.

## 보너스 과제

| 과제 | 구현과 확인 |
| --- | --- |
| `G-001` [동적 배열](dynamic_array.py) | 추가·꺼내기·변경과 저장 공간의 두 배 확장 |
| `G-002` [덱](linked_deque.py) | 기존 이중 연결 리스트로 양 끝 삽입·삭제, 스택·큐와의 차이 및 한계 |
| `G-003` [이진 트리](binary_tree.py) | 전위·중위·후위·레벨 순회 |
| `G-004` [이진 탐색 트리](binary_search_tree.py) | 삽입·탐색·삭제, 정렬된 중위 순회와 삽입 순서에 따른 트리 모양 |

네 묶음의 [실행 출력과 설계 설명](docs/bonuses.md)을 함께 확인할 수 있습니다.

## 테스트

```text
python -m unittest discover -s tests -v
```

자료구조의 경계 조건과 `main.py`의 표준 출력 형식을 검사합니다. [자동 테스트](tests/test_store.py) · [실행 기록 재현 코드](tests/evidence.py)
