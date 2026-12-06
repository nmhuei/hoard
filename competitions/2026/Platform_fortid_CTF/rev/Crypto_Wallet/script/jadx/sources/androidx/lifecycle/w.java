package androidx.lifecycle;

/* JADX INFO: loaded from: classes.dex */
public abstract class w {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final C.g f1483a;
    public boolean b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f1484c = -1;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final /* synthetic */ x f1485d;

    public w(x xVar, C.g gVar) {
        this.f1485d = xVar;
        this.f1483a = gVar;
    }

    public final void c(boolean z2) {
        if (z2 == this.b) {
            return;
        }
        this.b = z2;
        int i2 = z2 ? 1 : -1;
        x xVar = this.f1485d;
        int i3 = xVar.f1488c;
        xVar.f1488c = i2 + i3;
        if (!xVar.f1489d) {
            xVar.f1489d = true;
            while (true) {
                try {
                    int i4 = xVar.f1488c;
                    if (i3 == i4) {
                        break;
                    } else {
                        i3 = i4;
                    }
                } catch (Throwable th) {
                    xVar.f1489d = false;
                    throw th;
                }
            }
            xVar.f1489d = false;
        }
        if (this.b) {
            xVar.c(this);
        }
    }

    public void d() {
    }

    public abstract boolean e();
}
