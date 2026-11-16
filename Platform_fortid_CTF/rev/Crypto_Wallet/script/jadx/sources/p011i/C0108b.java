package p011i;

import android.view.View;
import androidx.appcompat.view.menu.ActionMenuItemView;
import p013j.AbstractViewOnTouchListenerC0154v0;
import p013j.C0124g;
import p013j.C0126h;
import p013j.C0130j;
import p013j.C0132k;

/* JADX INFO: renamed from: i.b, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0108b extends AbstractViewOnTouchListenerC0154v0 {

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final /* synthetic */ int f2469j = 0;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final /* synthetic */ View f2470k;

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public C0108b(ActionMenuItemView actionMenuItemView) {
        super(actionMenuItemView);
        this.f2470k = actionMenuItemView;
    }

    @Override // p013j.AbstractViewOnTouchListenerC0154v0
    public final C b() {
        C0124g c0124g;
        switch (this.f2469j) {
            case 0:
                AbstractC0109c abstractC0109c = ((ActionMenuItemView) this.f2470k).f985m;
                if (abstractC0109c == null || (c0124g = ((C0126h) abstractC0109c).f2718a.f2751t) == null) {
                    return null;
                }
                return c0124g.a();
            default:
                C0124g c0124g2 = ((C0130j) this.f2470k).f2734d.f2750s;
                if (c0124g2 == null) {
                    return null;
                }
                return c0124g2.a();
        }
    }

    @Override // p013j.AbstractViewOnTouchListenerC0154v0
    public final boolean c() {
        C cB;
        switch (this.f2469j) {
            case 0:
                ActionMenuItemView actionMenuItemView = (ActionMenuItemView) this.f2470k;
                l lVar = actionMenuItemView.f983k;
                return lVar != null && lVar.b(actionMenuItemView.f980h) && (cB = b()) != null && cB.b();
            default:
                ((C0130j) this.f2470k).f2734d.l();
                return true;
        }
    }

    @Override // p013j.AbstractViewOnTouchListenerC0154v0
    public boolean d() {
        switch (this.f2469j) {
            case 1:
                C0132k c0132k = ((C0130j) this.f2470k).f2734d;
                if (c0132k.f2752u != null) {
                    return false;
                }
                c0132k.e();
                return true;
            default:
                return super.d();
        }
    }

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public C0108b(C0130j c0130j, C0130j c0130j2) {
        super(c0130j2);
        this.f2470k = c0130j;
    }
}
