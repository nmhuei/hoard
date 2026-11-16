package androidx.lifecycle;

/* JADX INFO: renamed from: androidx.lifecycle.j, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0086j {
    public static EnumC0088l a(EnumC0089m enumC0089m) {
        T0.c.e(enumC0089m, "state");
        int iOrdinal = enumC0089m.ordinal();
        if (iOrdinal == 1) {
            return EnumC0088l.ON_CREATE;
        }
        if (iOrdinal == 2) {
            return EnumC0088l.ON_START;
        }
        if (iOrdinal != 3) {
            return null;
        }
        return EnumC0088l.ON_RESUME;
    }
}
