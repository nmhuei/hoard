package j1;

import java.security.PrivilegedAction;
import java.security.Security;

/* JADX INFO: loaded from: classes.dex */
public final class b implements PrivilegedAction {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f2829a;
    public final /* synthetic */ String b;

    public /* synthetic */ b(String str, int i2) {
        this.f2829a = i2;
        this.b = str;
    }

    @Override // java.security.PrivilegedAction
    public final Object run() {
        switch (this.f2829a) {
            case 0:
                return Security.getProperty(this.b);
            default:
                return System.getProperty(this.b);
        }
    }
}
