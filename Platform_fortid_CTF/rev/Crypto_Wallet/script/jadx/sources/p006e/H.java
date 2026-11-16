package p006e;

import A.a;
import B.i;
import K.AbstractC0033z;
import K.J;
import android.view.View;
import androidx.appcompat.widget.ActionBarOverlayLayout;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class H extends a {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final /* synthetic */ int f2092e;
    public final /* synthetic */ J f;

    public /* synthetic */ H(J j2, int i2) {
        this.f2092e = i2;
        this.f = j2;
    }

    @Override // K.L
    public final void a() {
        View view;
        J j2 = this.f;
        switch (this.f2092e) {
            case 0:
                if (j2.f2114u && (view = j2.f2106m) != null) {
                    view.setTranslationY(0.0f);
                    j2.f2103j.setTranslationY(0.0f);
                }
                j2.f2103j.setVisibility(8);
                j2.f2103j.setTransitioning(false);
                j2.f2118y = null;
                i iVar = j2.f2110q;
                if (iVar != null) {
                    iVar.E(j2.f2109p);
                    j2.f2109p = null;
                    j2.f2110q = null;
                }
                ActionBarOverlayLayout actionBarOverlayLayout = j2.f2102i;
                if (actionBarOverlayLayout != null) {
                    WeakHashMap weakHashMap = J.f401a;
                    AbstractC0033z.c(actionBarOverlayLayout);
                }
                break;
            default:
                j2.f2118y = null;
                j2.f2103j.requestLayout();
                break;
        }
    }
}
