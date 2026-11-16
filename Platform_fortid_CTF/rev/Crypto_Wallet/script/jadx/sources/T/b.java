package T;

/* JADX WARN: Failed to restore enum class, 'enum' modifier and super class removed */
/* JADX WARN: Unknown enum class pattern. Please report as an issue! */
/* JADX INFO: loaded from: classes.dex */
public final class b {
    public static final b g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public static final b f595h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public static final b f596i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public static final /* synthetic */ b[] f597j;

    /* JADX INFO: Fake field, exist only in values array */
    b EF0;

    static {
        b bVar = new b("PENALTY_LOG", 0);
        b bVar2 = new b("PENALTY_DEATH", 1);
        b bVar3 = new b("DETECT_FRAGMENT_REUSE", 2);
        g = bVar3;
        b bVar4 = new b("DETECT_FRAGMENT_TAG_USAGE", 3);
        f595h = bVar4;
        b bVar5 = new b("DETECT_RETAIN_INSTANCE_USAGE", 4);
        b bVar6 = new b("DETECT_SET_USER_VISIBLE_HINT", 5);
        b bVar7 = new b("DETECT_TARGET_FRAGMENT_USAGE", 6);
        b bVar8 = new b("DETECT_WRONG_FRAGMENT_CONTAINER", 7);
        f596i = bVar8;
        f597j = new b[]{bVar, bVar2, bVar3, bVar4, bVar5, bVar6, bVar7, bVar8};
    }

    public static b valueOf(String str) {
        return (b) Enum.valueOf(b.class, str);
    }

    public static b[] values() {
        return (b[]) f597j.clone();
    }
}
