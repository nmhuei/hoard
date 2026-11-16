package I0;

import android.view.View;

/* JADX INFO: renamed from: I0.b, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final /* synthetic */ class ViewOnFocusChangeListenerC0001b implements View.OnFocusChangeListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f295a;
    public final /* synthetic */ t b;

    public /* synthetic */ ViewOnFocusChangeListenerC0001b(t tVar, int i2) {
        this.f295a = i2;
        this.b = tVar;
    }

    @Override // android.view.View.OnFocusChangeListener
    public final void onFocusChange(View view, boolean z2) {
        switch (this.f295a) {
            case 0:
                C0004e c0004e = (C0004e) this.b;
                c0004e.t(c0004e.u());
                break;
            default:
                n nVar = (n) this.b;
                nVar.f319l = z2;
                nVar.q();
                if (!z2) {
                    nVar.t(false);
                    nVar.f320m = false;
                }
                break;
        }
    }
}
