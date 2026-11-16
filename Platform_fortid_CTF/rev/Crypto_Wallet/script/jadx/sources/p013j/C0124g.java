package p013j;

import C.g;
import android.content.Context;
import android.view.View;
import com.fortid.cryptowallet.R;
import p011i.E;
import p011i.m;
import p011i.u;
import p011i.w;

/* JADX INFO: renamed from: j.g, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0124g extends w {

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public final /* synthetic */ int f2716l = 0;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public final /* synthetic */ C0132k f2717m;

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public C0124g(C0132k c0132k, Context context, m mVar, View view) {
        super(R.attr.actionOverflowMenuStyle, context, view, mVar, true);
        this.f2717m = c0132k;
        this.f = 8388613;
        g gVar = c0132k.f2754w;
        this.f2571h = gVar;
        u uVar = this.f2572i;
        if (uVar != null) {
            uVar.i(gVar);
        }
    }

    @Override // p011i.w
    public final void c() {
        switch (this.f2716l) {
            case 0:
                C0132k c0132k = this.f2717m;
                c0132k.f2751t = null;
                c0132k.getClass();
                super.c();
                break;
            default:
                C0132k c0132k2 = this.f2717m;
                m mVar = c0132k2.f2736c;
                if (mVar != null) {
                    mVar.c(true);
                }
                c0132k2.f2750s = null;
                super.c();
                break;
        }
    }

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public C0124g(C0132k c0132k, Context context, E e2, View view) {
        super(R.attr.actionOverflowMenuStyle, context, view, e2, false);
        this.f2717m = c0132k;
        if (!e2.f2454A.f()) {
            View view2 = c0132k.f2740i;
            this.f2570e = view2 == null ? (View) c0132k.f2739h : view2;
        }
        g gVar = c0132k.f2754w;
        this.f2571h = gVar;
        u uVar = this.f2572i;
        if (uVar != null) {
            uVar.i(gVar);
        }
    }
}
