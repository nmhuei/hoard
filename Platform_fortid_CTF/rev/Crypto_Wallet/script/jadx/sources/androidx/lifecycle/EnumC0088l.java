package androidx.lifecycle;

/* JADX WARN: Failed to restore enum class, 'enum' modifier and super class removed */
/* JADX WARN: Unknown enum class pattern. Please report as an issue! */
/* JADX INFO: renamed from: androidx.lifecycle.l, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class EnumC0088l {
    private static final /* synthetic */ EnumC0088l[] $VALUES;
    public static final C0086j Companion;
    public static final EnumC0088l ON_ANY;
    public static final EnumC0088l ON_CREATE;
    public static final EnumC0088l ON_DESTROY;
    public static final EnumC0088l ON_PAUSE;
    public static final EnumC0088l ON_RESUME;
    public static final EnumC0088l ON_START;
    public static final EnumC0088l ON_STOP;

    static {
        EnumC0088l enumC0088l = new EnumC0088l("ON_CREATE", 0);
        ON_CREATE = enumC0088l;
        EnumC0088l enumC0088l2 = new EnumC0088l("ON_START", 1);
        ON_START = enumC0088l2;
        EnumC0088l enumC0088l3 = new EnumC0088l("ON_RESUME", 2);
        ON_RESUME = enumC0088l3;
        EnumC0088l enumC0088l4 = new EnumC0088l("ON_PAUSE", 3);
        ON_PAUSE = enumC0088l4;
        EnumC0088l enumC0088l5 = new EnumC0088l("ON_STOP", 4);
        ON_STOP = enumC0088l5;
        EnumC0088l enumC0088l6 = new EnumC0088l("ON_DESTROY", 5);
        ON_DESTROY = enumC0088l6;
        EnumC0088l enumC0088l7 = new EnumC0088l("ON_ANY", 6);
        ON_ANY = enumC0088l7;
        $VALUES = new EnumC0088l[]{enumC0088l, enumC0088l2, enumC0088l3, enumC0088l4, enumC0088l5, enumC0088l6, enumC0088l7};
        Companion = new C0086j();
    }

    public static EnumC0088l valueOf(String str) {
        return (EnumC0088l) Enum.valueOf(EnumC0088l.class, str);
    }

    public static EnumC0088l[] values() {
        return (EnumC0088l[]) $VALUES.clone();
    }

    public final EnumC0089m a() {
        switch (AbstractC0087k.f1469a[ordinal()]) {
            case 1:
            case 2:
                return EnumC0089m.f1471i;
            case 3:
            case 4:
                return EnumC0089m.f1472j;
            case 5:
                return EnumC0089m.f1473k;
            case 6:
                return EnumC0089m.g;
            default:
                throw new IllegalArgumentException(this + " has no target state");
        }
    }
}
