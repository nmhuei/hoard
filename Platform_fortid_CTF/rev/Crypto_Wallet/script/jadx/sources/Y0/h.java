package Y0;

/* JADX INFO: loaded from: classes.dex */
public abstract class h extends g {
    public static String Z(String str) {
        T0.c.e(str, "<this>");
        T0.c.e(str, "missingDelimiterValue");
        int iLastIndexOf = str.lastIndexOf(46, str.length() - 1);
        if (iLastIndexOf == -1) {
            return str;
        }
        String strSubstring = str.substring(iLastIndexOf + 1, str.length());
        T0.c.d(strSubstring, "substring(...)");
        return strSubstring;
    }
}
