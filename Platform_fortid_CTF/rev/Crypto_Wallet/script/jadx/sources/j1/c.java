package j1;

import java.security.AccessControlException;
import java.security.AccessController;
import java.util.Map;

/* JADX INFO: loaded from: classes.dex */
public abstract class c {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static final ThreadLocal f2830a = new ThreadLocal();

    public static String a(String str) {
        String str2;
        String str3 = (String) AccessController.doPrivileged(new b(str, 0));
        if (str3 != null) {
            return str3;
        }
        Map map = (Map) f2830a.get();
        return (map == null || (str2 = (String) map.get(str)) == null) ? (String) AccessController.doPrivileged(new b(str, 1)) : str2;
    }

    public static boolean b(String str) {
        try {
            String strA = a(str);
            if (strA != null && strA.length() == 4) {
                if (strA.charAt(0) != 't' && strA.charAt(0) != 'T') {
                    return false;
                }
                if (strA.charAt(1) != 'r' && strA.charAt(1) != 'R') {
                    return false;
                }
                if (strA.charAt(2) == 'u' || strA.charAt(2) == 'U') {
                    return strA.charAt(3) == 'e' || strA.charAt(3) == 'E';
                }
                return false;
            }
            return false;
        } catch (AccessControlException unused) {
            return false;
        }
    }
}
