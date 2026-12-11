# room.py 함수 진행 흐름

```mermaid
flowchart TD
    A[프로그램 시작] --> B{직접 실행 여부}
    B -- 예 --> C["play_game()"]
    B -- 아니오 --> Z[모듈 함수 정의만 수행]

    C --> D["start_game()"]
    D --> E[문제 목록과 lives=3 반환]
    E --> F[문제 목록 순회: enumerate]
    F --> G{남은 lives > 0?}
    G -- 아니오 --> N[문제 순회 종료]
    G -- 예 --> H["show_question(number, question)"]
    H --> I{입력값}
    I -- h --> J["show_hint(hint)"]
    J --> G
    I -- 정답 --> K["check_answer(answer, correct_answer)"]
    K -- True --> L[획득 숫자를 digits에 추가]
    L --> F
    I -- 오답 --> M["lose_life(lives): lives 1 감소"]
    M --> G

    F --> N
    N --> O{lives > 0?}
    O -- 예 --> P["get_password(digits): 숫자 이어 붙이기"]
    P --> Q[최종 비밀번호 입력]
    Q --> R["escape(password, entered_password)"]
    R --> S["check_answer(entered_password, password)"]
    S -- True --> T[탈출 성공]
    S -- False --> U["lose_life(lives): lives 1 감소"]
    U --> V{lives > 0?}
    V -- 예 --> Q
    V -- 아니오 --> W[탈출 실패 출력]
    O -- 아니오 --> W
    T --> X[재시작 입력]
    W --> X
    X --> Y{입력이 y 또는 n?}
    Y -- 아니오 --> X
    Y -- y --> D
    Y -- n --> AA[게임 종료]
```
