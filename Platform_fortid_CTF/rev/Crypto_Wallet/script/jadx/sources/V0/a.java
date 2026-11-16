package V0;

import T0.c;
import java.util.Random;
import java.util.concurrent.ThreadLocalRandom;

/* JADX INFO: loaded from: classes.dex */
public final class a extends U0.a {
    @Override // U0.a
    public final Random a() {
        ThreadLocalRandom threadLocalRandomCurrent = ThreadLocalRandom.current();
        c.d(threadLocalRandomCurrent, "current(...)");
        return threadLocalRandomCurrent;
    }
}
