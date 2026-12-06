package androidx.lifecycle;

/* JADX WARN: Failed to restore enum class, 'enum' modifier and super class removed */
/* JADX WARN: Unknown enum class pattern. Please report as an issue! */
/* JADX INFO: renamed from: androidx.lifecycle.m, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class EnumC0089m {
    public static final EnumC0089m g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public static final EnumC0089m f1470h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public static final EnumC0089m f1471i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public static final EnumC0089m f1472j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public static final EnumC0089m f1473k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public static final /* synthetic */ EnumC0089m[] f1474l;

    static {
        EnumC0089m enumC0089m = new EnumC0089m("DESTROYED", 0);
        g = enumC0089m;
        EnumC0089m enumC0089m2 = new EnumC0089m("INITIALIZED", 1);
        f1470h = enumC0089m2;
        EnumC0089m enumC0089m3 = new EnumC0089m("CREATED", 2);
        f1471i = enumC0089m3;
        EnumC0089m enumC0089m4 = new EnumC0089m("STARTED", 3);
        f1472j = enumC0089m4;
        EnumC0089m enumC0089m5 = new EnumC0089m("RESUMED", 4);
        f1473k = enumC0089m5;
        f1474l = new EnumC0089m[]{enumC0089m, enumC0089m2, enumC0089m3, enumC0089m4, enumC0089m5};
    }

    public static EnumC0089m valueOf(String str) {
        return (EnumC0089m) Enum.valueOf(EnumC0089m.class, str);
    }

    public static EnumC0089m[] values() {
        return (EnumC0089m[]) f1474l.clone();
    }
}
