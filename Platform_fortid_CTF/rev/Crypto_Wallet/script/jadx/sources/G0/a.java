package G0;

import android.view.View;
import android.view.ViewGroup;
import androidx.coordinatorlayout.widget.CoordinatorLayout;
import com.google.android.material.sidesheet.SideSheetBehavior;

/* JADX INFO: loaded from: classes.dex */
public final class a extends A.a {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final /* synthetic */ int f176e;
    public final SideSheetBehavior f;

    public /* synthetic */ a(SideSheetBehavior sideSheetBehavior, int i2) {
        this.f176e = i2;
        this.f = sideSheetBehavior;
    }

    @Override // A.a
    public final int J() {
        switch (this.f176e) {
            case 0:
                SideSheetBehavior sideSheetBehavior = this.f;
                return Math.max(0, sideSheetBehavior.f1855n + sideSheetBehavior.f1856o);
            default:
                SideSheetBehavior sideSheetBehavior2 = this.f;
                return Math.max(0, (sideSheetBehavior2.f1854m - sideSheetBehavior2.f1853l) - sideSheetBehavior2.f1856o);
        }
    }

    @Override // A.a
    public final int K() {
        switch (this.f176e) {
            case 0:
                SideSheetBehavior sideSheetBehavior = this.f;
                return (-sideSheetBehavior.f1853l) - sideSheetBehavior.f1856o;
            default:
                return this.f.f1854m;
        }
    }

    @Override // A.a
    public final int M() {
        switch (this.f176e) {
            case 0:
                return this.f.f1856o;
            default:
                return this.f.f1854m;
        }
    }

    @Override // A.a
    public final int N() {
        switch (this.f176e) {
            case 0:
                return -this.f.f1853l;
            default:
                return J();
        }
    }

    @Override // A.a
    public final int O(View view) {
        switch (this.f176e) {
            case 0:
                return view.getRight() + this.f.f1856o;
            default:
                return view.getLeft() - this.f.f1856o;
        }
    }

    @Override // A.a
    public final int P(CoordinatorLayout coordinatorLayout) {
        switch (this.f176e) {
            case 0:
                return coordinatorLayout.getLeft();
            default:
                return coordinatorLayout.getRight();
        }
    }

    @Override // A.a
    public final int Q() {
        switch (this.f176e) {
            case 0:
                return 1;
            default:
                return 0;
        }
    }

    @Override // A.a
    public final boolean W(float f) {
        switch (this.f176e) {
            case 0:
                return f > 0.0f;
            default:
                return f < 0.0f;
        }
    }

    @Override // A.a
    public final boolean Z(View view) {
        switch (this.f176e) {
            case 0:
                return view.getRight() < (J() - K()) / 2;
            default:
                return view.getLeft() > (J() + this.f.f1854m) / 2;
        }
    }

    @Override // A.a
    public final boolean a0(float f, float f2) {
        switch (this.f176e) {
            case 0:
                if (Math.abs(f) > Math.abs(f2)) {
                    float fAbs = Math.abs(f);
                    this.f.getClass();
                    if (fAbs > 500) {
                        return true;
                    }
                }
                return false;
            default:
                if (Math.abs(f) > Math.abs(f2)) {
                    float fAbs2 = Math.abs(f);
                    this.f.getClass();
                    if (fAbs2 > 500) {
                        return true;
                    }
                }
                return false;
        }
    }

    @Override // A.a
    public final int g(ViewGroup.MarginLayoutParams marginLayoutParams) {
        switch (this.f176e) {
            case 0:
                return marginLayoutParams.leftMargin;
            default:
                return marginLayoutParams.rightMargin;
        }
    }

    @Override // A.a
    public final float h(int i2) {
        switch (this.f176e) {
            case 0:
                float fK = K();
                return (i2 - fK) / (J() - fK);
            default:
                float f = this.f.f1854m;
                return (f - i2) / (f - J());
        }
    }

    @Override // A.a
    public final boolean x0(View view, float f) {
        switch (this.f176e) {
            case 0:
                float left = view.getLeft();
                SideSheetBehavior sideSheetBehavior = this.f;
                float fAbs = Math.abs((f * sideSheetBehavior.f1852k) + left);
                sideSheetBehavior.getClass();
                return fAbs > 0.5f;
            default:
                float right = view.getRight();
                SideSheetBehavior sideSheetBehavior2 = this.f;
                float fAbs2 = Math.abs((f * sideSheetBehavior2.f1852k) + right);
                sideSheetBehavior2.getClass();
                return fAbs2 > 0.5f;
        }
    }

    @Override // A.a
    public final void y0(ViewGroup.MarginLayoutParams marginLayoutParams, int i2, int i3) {
        switch (this.f176e) {
            case 0:
                if (i2 <= this.f.f1854m) {
                    marginLayoutParams.leftMargin = i3;
                }
                break;
            default:
                int i4 = this.f.f1854m;
                if (i2 <= i4) {
                    marginLayoutParams.rightMargin = i4 - i2;
                }
                break;
        }
    }
}
