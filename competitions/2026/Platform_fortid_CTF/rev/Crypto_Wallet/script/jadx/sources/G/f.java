package G;

import android.os.LocaleList;
import java.util.Locale;

/* JADX INFO: loaded from: classes.dex */
public final class f {
    public static final f b = new f(new g(new LocaleList(new Locale[0])));

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final g f173a;

    public f(g gVar) {
        this.f173a = gVar;
    }

    public static f a(String str) {
        if (str == null || str.isEmpty()) {
            return b;
        }
        String[] strArrSplit = str.split(",", -1);
        int length = strArrSplit.length;
        Locale[] localeArr = new Locale[length];
        for (int i2 = 0; i2 < length; i2++) {
            String str2 = strArrSplit[i2];
            int i3 = e.f172a;
            localeArr[i2] = Locale.forLanguageTag(str2);
        }
        return new f(new g(new LocaleList(localeArr)));
    }

    public final boolean equals(Object obj) {
        if (obj instanceof f) {
            if (this.f173a.equals(((f) obj).f173a)) {
                return true;
            }
        }
        return false;
    }

    public final int hashCode() {
        return this.f173a.f174a.hashCode();
    }

    public final String toString() {
        return this.f173a.f174a.toString();
    }
}
