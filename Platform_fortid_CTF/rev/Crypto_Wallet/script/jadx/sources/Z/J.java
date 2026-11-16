package Z;

import android.view.View;
import android.view.ViewGroup;

/* JADX INFO: loaded from: classes.dex */
public final class J {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f655a;
    public final /* synthetic */ L b;

    public /* synthetic */ J(L l2, int i2) {
        this.f655a = i2;
        this.b = l2;
    }

    public final int a(View view) {
        switch (this.f655a) {
            case 0:
                M m2 = (M) view.getLayoutParams();
                this.b.getClass();
                return view.getRight() + ((M) view.getLayoutParams()).b.right + ((ViewGroup.MarginLayoutParams) m2).rightMargin;
            default:
                M m3 = (M) view.getLayoutParams();
                this.b.getClass();
                return view.getBottom() + ((M) view.getLayoutParams()).b.bottom + ((ViewGroup.MarginLayoutParams) m3).bottomMargin;
        }
    }

    public final int b(View view) {
        switch (this.f655a) {
            case 0:
                M m2 = (M) view.getLayoutParams();
                this.b.getClass();
                return (view.getLeft() - ((M) view.getLayoutParams()).b.left) - ((ViewGroup.MarginLayoutParams) m2).leftMargin;
            default:
                M m3 = (M) view.getLayoutParams();
                this.b.getClass();
                return (view.getTop() - ((M) view.getLayoutParams()).b.top) - ((ViewGroup.MarginLayoutParams) m3).topMargin;
        }
    }

    public final int c() {
        switch (this.f655a) {
            case 0:
                L l2 = this.b;
                return l2.f669n - l2.F();
            default:
                L l3 = this.b;
                return l3.f670o - l3.D();
        }
    }

    public final int d() {
        switch (this.f655a) {
            case 0:
                return this.b.E();
            default:
                return this.b.G();
        }
    }
}
