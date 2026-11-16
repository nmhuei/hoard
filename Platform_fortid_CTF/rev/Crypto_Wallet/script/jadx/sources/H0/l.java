package H0;

import android.os.Handler;
import android.os.Message;

/* JADX INFO: loaded from: classes.dex */
public final class l implements Handler.Callback {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ n f256a;

    public l(n nVar) {
        this.f256a = nVar;
    }

    @Override // android.os.Handler.Callback
    public final boolean handleMessage(Message message) {
        if (message.what != 0) {
            return false;
        }
        n nVar = this.f256a;
        m mVar = (m) message.obj;
        synchronized (nVar.f260a) {
            if (((m) nVar.f261c) == mVar || ((m) nVar.f262d) == mVar) {
                nVar.b(mVar, 2);
            }
        }
        return true;
    }
}
