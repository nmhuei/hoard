package Z;

import android.graphics.Rect;
import android.view.View;
import android.view.ViewGroup;

/* JADX INFO: renamed from: Z.y, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0057y extends AbstractC0058z {

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final /* synthetic */ int f872d;

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public /* synthetic */ C0057y(L l2, int i2) {
        super(l2);
        this.f872d = i2;
    }

    @Override // Z.AbstractC0058z
    public final int b(View view) {
        switch (this.f872d) {
            case 0:
                M m2 = (M) view.getLayoutParams();
                ((L) this.b).getClass();
                return view.getRight() + ((M) view.getLayoutParams()).b.right + ((ViewGroup.MarginLayoutParams) m2).rightMargin;
            default:
                M m3 = (M) view.getLayoutParams();
                ((L) this.b).getClass();
                return view.getBottom() + ((M) view.getLayoutParams()).b.bottom + ((ViewGroup.MarginLayoutParams) m3).bottomMargin;
        }
    }

    @Override // Z.AbstractC0058z
    public final int c(View view) {
        switch (this.f872d) {
            case 0:
                M m2 = (M) view.getLayoutParams();
                ((L) this.b).getClass();
                return L.A(view) + ((ViewGroup.MarginLayoutParams) m2).leftMargin + ((ViewGroup.MarginLayoutParams) m2).rightMargin;
            default:
                M m3 = (M) view.getLayoutParams();
                ((L) this.b).getClass();
                return L.z(view) + ((ViewGroup.MarginLayoutParams) m3).topMargin + ((ViewGroup.MarginLayoutParams) m3).bottomMargin;
        }
    }

    @Override // Z.AbstractC0058z
    public final int d(View view) {
        switch (this.f872d) {
            case 0:
                M m2 = (M) view.getLayoutParams();
                ((L) this.b).getClass();
                return L.z(view) + ((ViewGroup.MarginLayoutParams) m2).topMargin + ((ViewGroup.MarginLayoutParams) m2).bottomMargin;
            default:
                M m3 = (M) view.getLayoutParams();
                ((L) this.b).getClass();
                return L.A(view) + ((ViewGroup.MarginLayoutParams) m3).leftMargin + ((ViewGroup.MarginLayoutParams) m3).rightMargin;
        }
    }

    @Override // Z.AbstractC0058z
    public final int e(View view) {
        switch (this.f872d) {
            case 0:
                M m2 = (M) view.getLayoutParams();
                ((L) this.b).getClass();
                return (view.getLeft() - ((M) view.getLayoutParams()).b.left) - ((ViewGroup.MarginLayoutParams) m2).leftMargin;
            default:
                M m3 = (M) view.getLayoutParams();
                ((L) this.b).getClass();
                return (view.getTop() - ((M) view.getLayoutParams()).b.top) - ((ViewGroup.MarginLayoutParams) m3).topMargin;
        }
    }

    @Override // Z.AbstractC0058z
    public final int f() {
        switch (this.f872d) {
            case 0:
                return ((L) this.b).f669n;
            default:
                return ((L) this.b).f670o;
        }
    }

    @Override // Z.AbstractC0058z
    public final int g() {
        switch (this.f872d) {
            case 0:
                L l2 = (L) this.b;
                return l2.f669n - l2.F();
            default:
                L l3 = (L) this.b;
                return l3.f670o - l3.D();
        }
    }

    @Override // Z.AbstractC0058z
    public final int h() {
        switch (this.f872d) {
            case 0:
                return ((L) this.b).F();
            default:
                return ((L) this.b).D();
        }
    }

    @Override // Z.AbstractC0058z
    public final int i() {
        switch (this.f872d) {
            case 0:
                return ((L) this.b).f667l;
            default:
                return ((L) this.b).f668m;
        }
    }

    @Override // Z.AbstractC0058z
    public final int j() {
        switch (this.f872d) {
            case 0:
                return ((L) this.b).f668m;
            default:
                return ((L) this.b).f667l;
        }
    }

    @Override // Z.AbstractC0058z
    public final int k() {
        switch (this.f872d) {
            case 0:
                return ((L) this.b).E();
            default:
                return ((L) this.b).G();
        }
    }

    @Override // Z.AbstractC0058z
    public final int l() {
        switch (this.f872d) {
            case 0:
                L l2 = (L) this.b;
                return (l2.f669n - l2.E()) - l2.F();
            default:
                L l3 = (L) this.b;
                return (l3.f670o - l3.G()) - l3.D();
        }
    }

    @Override // Z.AbstractC0058z
    public final int n(View view) {
        switch (this.f872d) {
            case 0:
                L l2 = (L) this.b;
                Rect rect = (Rect) this.f874c;
                l2.K(view, rect);
                return rect.right;
            default:
                L l3 = (L) this.b;
                Rect rect2 = (Rect) this.f874c;
                l3.K(view, rect2);
                return rect2.bottom;
        }
    }

    @Override // Z.AbstractC0058z
    public final int o(View view) {
        switch (this.f872d) {
            case 0:
                L l2 = (L) this.b;
                Rect rect = (Rect) this.f874c;
                l2.K(view, rect);
                return rect.left;
            default:
                L l3 = (L) this.b;
                Rect rect2 = (Rect) this.f874c;
                l3.K(view, rect2);
                return rect2.top;
        }
    }

    @Override // Z.AbstractC0058z
    public final void p(int i2) {
        switch (this.f872d) {
            case 0:
                ((L) this.b).O(i2);
                break;
            default:
                ((L) this.b).P(i2);
                break;
        }
    }
}
