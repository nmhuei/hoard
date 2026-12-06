package p013j;

import androidx.appcompat.widget.Toolbar;
import p011i.o;

/* JADX INFO: loaded from: classes.dex */
public final /* synthetic */ class V0 implements Runnable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f2675a;
    public final /* synthetic */ Toolbar b;

    public /* synthetic */ V0(Toolbar toolbar, int i2) {
        this.f2675a = i2;
        this.b = toolbar;
    }

    @Override // java.lang.Runnable
    public final void run() {
        switch (this.f2675a) {
            case 0:
                Y0 y1 = this.b.f1087L;
                o oVar = y1 == null ? null : y1.b;
                if (oVar != null) {
                    oVar.collapseActionView();
                }
                break;
            default:
                this.b.n();
                break;
        }
    }
}
