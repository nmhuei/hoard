package Z;

import android.content.Context;
import android.graphics.PointF;
import android.util.DisplayMetrics;
import android.view.View;
import android.view.animation.DecelerateInterpolator;
import com.google.android.material.carousel.CarouselLayoutManager;

/* JADX INFO: loaded from: classes.dex */
public final class A extends C0056x {

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public final /* synthetic */ int f644q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public final /* synthetic */ Object f645r;

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public /* synthetic */ A(Object obj, Context context, int i2) {
        super(context);
        this.f644q = i2;
        this.f645r = obj;
    }

    @Override // Z.C0056x
    public int b(View view, int i2) {
        switch (this.f644q) {
            case 1:
                ((CarouselLayoutManager) this.f645r).getClass();
                return 0;
            default:
                return super.b(view, i2);
        }
    }

    @Override // Z.C0056x
    public int c(View view, int i2) {
        switch (this.f644q) {
            case 1:
                ((CarouselLayoutManager) this.f645r).getClass();
                return 0;
            default:
                return super.c(view, i2);
        }
    }

    @Override // Z.C0056x
    public float d(DisplayMetrics displayMetrics) {
        switch (this.f644q) {
            case 0:
                return 100.0f / displayMetrics.densityDpi;
            default:
                return super.d(displayMetrics);
        }
    }

    @Override // Z.C0056x
    public int e(int i2) {
        switch (this.f644q) {
            case 0:
                return Math.min(100, super.e(i2));
            default:
                return super.e(i2);
        }
    }

    @Override // Z.C0056x
    public PointF f(int i2) {
        switch (this.f644q) {
            case 1:
                ((CarouselLayoutManager) this.f645r).getClass();
                return null;
            default:
                return super.f(i2);
        }
    }

    @Override // Z.C0056x
    public void h(View view, V v2) {
        switch (this.f644q) {
            case 0:
                B b = (B) this.f645r;
                int[] iArrA = b.a(b.f646a.getLayoutManager(), view);
                int i2 = iArrA[0];
                int i3 = iArrA[1];
                int iCeil = (int) Math.ceil(((double) e(Math.max(Math.abs(i2), Math.abs(i3)))) / 0.3356d);
                if (iCeil > 0) {
                    DecelerateInterpolator decelerateInterpolator = this.f865j;
                    v2.f684a = i2;
                    v2.b = i3;
                    v2.f685c = iCeil;
                    v2.f687e = decelerateInterpolator;
                    v2.f = true;
                }
                break;
            default:
                super.h(view, v2);
                break;
        }
    }
}
