package H;

import android.util.Base64;
import java.util.List;

/* JADX INFO: loaded from: classes.dex */
public final class f {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final String f193a;
    public final String b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final String f194c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final List f195d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final String f196e;

    public f(String str, String str2, String str3, List list) {
        str.getClass();
        this.f193a = str;
        str2.getClass();
        this.b = str2;
        this.f194c = str3;
        list.getClass();
        this.f195d = list;
        this.f196e = str + "-" + str2 + "-" + str3;
    }

    public final String toString() {
        StringBuilder sb = new StringBuilder();
        sb.append("FontRequest {mProviderAuthority: " + this.f193a + ", mProviderPackage: " + this.b + ", mQuery: " + this.f194c + ", mCertificates:");
        int i2 = 0;
        while (true) {
            List list = this.f195d;
            if (i2 >= list.size()) {
                sb.append("}mCertificatesArray: 0");
                return sb.toString();
            }
            sb.append(" [");
            List list2 = (List) list.get(i2);
            for (int i3 = 0; i3 < list2.size(); i3++) {
                sb.append(" \"");
                sb.append(Base64.encodeToString((byte[]) list2.get(i3), 0));
                sb.append("\"");
            }
            sb.append(" ]");
            i2++;
        }
    }
}
