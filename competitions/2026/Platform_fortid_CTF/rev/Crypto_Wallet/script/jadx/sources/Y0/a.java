package Y0;

import java.nio.charset.Charset;

/* JADX INFO: loaded from: classes.dex */
public abstract class a {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static final Charset f643a;

    static {
        Charset charsetForName = Charset.forName("UTF-8");
        T0.c.d(charsetForName, "forName(...)");
        f643a = charsetForName;
        T0.c.d(Charset.forName("UTF-16"), "forName(...)");
        T0.c.d(Charset.forName("UTF-16BE"), "forName(...)");
        T0.c.d(Charset.forName("UTF-16LE"), "forName(...)");
        T0.c.d(Charset.forName("US-ASCII"), "forName(...)");
        T0.c.d(Charset.forName("ISO-8859-1"), "forName(...)");
    }
}
