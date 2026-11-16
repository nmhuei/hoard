package p011i;

import C.g;
import android.view.ActionProvider;

/* JADX INFO: loaded from: classes.dex */
public final class p implements ActionProvider.VisibilityListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public g f2558a;
    public final ActionProvider b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ t f2559c;

    public p(t tVar, ActionProvider actionProvider) {
        this.f2559c = tVar;
        this.b = actionProvider;
    }

    @Override // android.view.ActionProvider.VisibilityListener
    public final void onActionProviderVisibilityChanged(boolean z2) {
        g gVar = this.f2558a;
        if (gVar != null) {
            m mVar = ((o) gVar.b).f2545n;
            mVar.f2513h = true;
            mVar.p(true);
        }
    }
}
