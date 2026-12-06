package Z;

import K.C0010b;
import android.os.Bundle;
import android.view.View;
import android.view.ViewGroup;
import android.view.accessibility.AccessibilityEvent;
import android.view.accessibility.AccessibilityNodeInfo;
import androidx.recyclerview.widget.RecyclerView;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class b0 extends C0010b {

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final c0 f725d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final WeakHashMap f726e = new WeakHashMap();

    public b0(c0 c0Var) {
        this.f725d = c0Var;
    }

    @Override // K.C0010b
    public final boolean a(View view, AccessibilityEvent accessibilityEvent) {
        C0010b c0010b = (C0010b) this.f726e.get(view);
        return c0010b != null ? c0010b.a(view, accessibilityEvent) : this.f438a.dispatchPopulateAccessibilityEvent(view, accessibilityEvent);
    }

    @Override // K.C0010b
    public final C.g b(View view) {
        C0010b c0010b = (C0010b) this.f726e.get(view);
        return c0010b != null ? c0010b.b(view) : super.b(view);
    }

    @Override // K.C0010b
    public final void c(View view, AccessibilityEvent accessibilityEvent) {
        C0010b c0010b = (C0010b) this.f726e.get(view);
        if (c0010b != null) {
            c0010b.c(view, accessibilityEvent);
        } else {
            super.c(view, accessibilityEvent);
        }
    }

    @Override // K.C0010b
    public final void d(View view, L.g gVar) {
        c0 c0Var = this.f725d;
        boolean zK = c0Var.f728d.K();
        View.AccessibilityDelegate accessibilityDelegate = this.f438a;
        AccessibilityNodeInfo accessibilityNodeInfo = gVar.f493a;
        if (!zK) {
            RecyclerView recyclerView = c0Var.f728d;
            if (recyclerView.getLayoutManager() != null) {
                recyclerView.getLayoutManager().V(view, gVar);
                C0010b c0010b = (C0010b) this.f726e.get(view);
                if (c0010b != null) {
                    c0010b.d(view, gVar);
                    return;
                } else {
                    accessibilityDelegate.onInitializeAccessibilityNodeInfo(view, accessibilityNodeInfo);
                    return;
                }
            }
        }
        accessibilityDelegate.onInitializeAccessibilityNodeInfo(view, accessibilityNodeInfo);
    }

    @Override // K.C0010b
    public final void e(View view, AccessibilityEvent accessibilityEvent) {
        C0010b c0010b = (C0010b) this.f726e.get(view);
        if (c0010b != null) {
            c0010b.e(view, accessibilityEvent);
        } else {
            super.e(view, accessibilityEvent);
        }
    }

    @Override // K.C0010b
    public final boolean f(ViewGroup viewGroup, View view, AccessibilityEvent accessibilityEvent) {
        C0010b c0010b = (C0010b) this.f726e.get(viewGroup);
        return c0010b != null ? c0010b.f(viewGroup, view, accessibilityEvent) : this.f438a.onRequestSendAccessibilityEvent(viewGroup, view, accessibilityEvent);
    }

    @Override // K.C0010b
    public final boolean g(View view, int i2, Bundle bundle) {
        c0 c0Var = this.f725d;
        if (!c0Var.f728d.K()) {
            RecyclerView recyclerView = c0Var.f728d;
            if (recyclerView.getLayoutManager() != null) {
                C0010b c0010b = (C0010b) this.f726e.get(view);
                if (c0010b != null) {
                    if (c0010b.g(view, i2, bundle)) {
                        return true;
                    }
                } else if (super.g(view, i2, bundle)) {
                    return true;
                }
                S s2 = recyclerView.getLayoutManager().b.b;
                return false;
            }
        }
        return super.g(view, i2, bundle);
    }

    @Override // K.C0010b
    public final void h(View view, int i2) {
        C0010b c0010b = (C0010b) this.f726e.get(view);
        if (c0010b != null) {
            c0010b.h(view, i2);
        } else {
            super.h(view, i2);
        }
    }

    @Override // K.C0010b
    public final void i(View view, AccessibilityEvent accessibilityEvent) {
        C0010b c0010b = (C0010b) this.f726e.get(view);
        if (c0010b != null) {
            c0010b.i(view, accessibilityEvent);
        } else {
            super.i(view, accessibilityEvent);
        }
    }
}
