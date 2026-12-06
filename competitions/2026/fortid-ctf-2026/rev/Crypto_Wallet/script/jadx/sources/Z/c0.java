package Z;

import K.C0010b;
import android.os.Bundle;
import android.view.View;
import android.view.accessibility.AccessibilityEvent;
import android.view.accessibility.AccessibilityNodeInfo;
import androidx.recyclerview.widget.RecyclerView;

/* JADX INFO: loaded from: classes.dex */
public final class c0 extends C0010b {

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final RecyclerView f728d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final b0 f729e;

    public c0(RecyclerView recyclerView) {
        this.f728d = recyclerView;
        b0 b0Var = this.f729e;
        if (b0Var != null) {
            this.f729e = b0Var;
        } else {
            this.f729e = new b0(this);
        }
    }

    @Override // K.C0010b
    public final void c(View view, AccessibilityEvent accessibilityEvent) {
        super.c(view, accessibilityEvent);
        if (!(view instanceof RecyclerView) || this.f728d.K()) {
            return;
        }
        RecyclerView recyclerView = (RecyclerView) view;
        if (recyclerView.getLayoutManager() != null) {
            recyclerView.getLayoutManager().T(accessibilityEvent);
        }
    }

    @Override // K.C0010b
    public final void d(View view, L.g gVar) {
        View.AccessibilityDelegate accessibilityDelegate = this.f438a;
        AccessibilityNodeInfo accessibilityNodeInfo = gVar.f493a;
        accessibilityDelegate.onInitializeAccessibilityNodeInfo(view, accessibilityNodeInfo);
        RecyclerView recyclerView = this.f728d;
        if (recyclerView.K() || recyclerView.getLayoutManager() == null) {
            return;
        }
        L layoutManager = recyclerView.getLayoutManager();
        RecyclerView recyclerView2 = layoutManager.b;
        S s2 = recyclerView2.b;
        if (recyclerView2.canScrollVertically(-1) || layoutManager.b.canScrollHorizontally(-1)) {
            gVar.a(8192);
            accessibilityNodeInfo.setScrollable(true);
        }
        if (layoutManager.b.canScrollVertically(1) || layoutManager.b.canScrollHorizontally(1)) {
            gVar.a(4096);
            accessibilityNodeInfo.setScrollable(true);
        }
        X x2 = recyclerView2.f1544c0;
        accessibilityNodeInfo.setCollectionInfo(AccessibilityNodeInfo.CollectionInfo.obtain(layoutManager.J(s2, x2), layoutManager.x(s2, x2), false, 0));
    }

    /* JADX WARN: Code duplicated, block: B:21:0x0056 A[PHI: r0
      0x0056: PHI (r0v8 int) = (r0v4 int), (r0v12 int) binds: [B:27:0x0073, B:19:0x0046] A[DONT_GENERATE, DONT_INLINE]] */
    @Override // K.C0010b
    public final boolean g(View view, int i2, Bundle bundle) {
        int iG;
        int iE;
        if (super.g(view, i2, bundle)) {
            return true;
        }
        RecyclerView recyclerView = this.f728d;
        if (recyclerView.K() || recyclerView.getLayoutManager() == null) {
            return false;
        }
        L layoutManager = recyclerView.getLayoutManager();
        RecyclerView recyclerView2 = layoutManager.b;
        S s2 = recyclerView2.b;
        if (i2 == 4096) {
            iG = recyclerView2.canScrollVertically(1) ? (layoutManager.f670o - layoutManager.G()) - layoutManager.D() : 0;
            if (layoutManager.b.canScrollHorizontally(1)) {
                iE = (layoutManager.f669n - layoutManager.E()) - layoutManager.F();
            } else {
                iE = 0;
            }
        } else if (i2 != 8192) {
            iE = 0;
            iG = 0;
        } else {
            iG = recyclerView2.canScrollVertically(-1) ? -((layoutManager.f670o - layoutManager.G()) - layoutManager.D()) : 0;
            if (layoutManager.b.canScrollHorizontally(-1)) {
                iE = -((layoutManager.f669n - layoutManager.E()) - layoutManager.F());
            } else {
                iE = 0;
            }
        }
        if (iG == 0 && iE == 0) {
            return false;
        }
        layoutManager.b.Z(iE, iG, true);
        return true;
    }
}
