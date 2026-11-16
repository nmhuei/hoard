package M0;

import java.util.Collection;

/* JADX INFO: loaded from: classes.dex */
public abstract class e extends d {
    public static int A0(Iterable iterable) {
        T0.c.e(iterable, "<this>");
        if (iterable instanceof Collection) {
            return ((Collection) iterable).size();
        }
        return 10;
    }
}
