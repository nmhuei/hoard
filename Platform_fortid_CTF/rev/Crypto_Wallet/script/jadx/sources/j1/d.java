package j1;

import java.security.PrivilegedAction;

/* JADX INFO: loaded from: classes.dex */
public final class d implements PrivilegedAction {
    @Override // java.security.PrivilegedAction
    public final Object run() {
        return System.getProperty("line.separator");
    }
}
