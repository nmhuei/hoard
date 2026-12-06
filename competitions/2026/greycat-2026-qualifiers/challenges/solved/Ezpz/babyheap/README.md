# babyheap  ·  Ezpz

## Challenge

## Handout

```
handout/
├── babyheap.cpp
├── babyheap
├── Dockerfile
└── flag.txt
```

## Analysis

C++ menu application with classes `Monkey` (int arms, int legs, char name[32]) and `Greycat`; MAX 10 each; helper `meow(char*)`. `cin >> name` into `name[32]` allows overflow — heap/vtable object confusion exploit. x86-64 PIE, not stripped.

## Dead ends
