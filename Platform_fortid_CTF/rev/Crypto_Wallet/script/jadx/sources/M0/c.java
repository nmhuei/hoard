package M0;

import java.util.Iterator;
import java.util.List;

/* JADX INFO: loaded from: classes.dex */
public abstract class c extends i {
    public static String B0(List list, String str) {
        T0.c.e(list, "<this>");
        StringBuilder sb = new StringBuilder();
        sb.append((CharSequence) "");
        Iterator it = list.iterator();
        int i2 = 0;
        while (it.hasNext()) {
            Object next = it.next();
            i2++;
            if (i2 > 1) {
                sb.append((CharSequence) str);
            }
            if (next != null ? next instanceof CharSequence : true) {
                sb.append((CharSequence) next);
            } else if (next instanceof Character) {
                sb.append(((Character) next).charValue());
            } else {
                sb.append((CharSequence) String.valueOf(next));
            }
        }
        sb.append((CharSequence) "");
        String string = sb.toString();
        T0.c.d(string, "toString(...)");
        return string;
    }
}
