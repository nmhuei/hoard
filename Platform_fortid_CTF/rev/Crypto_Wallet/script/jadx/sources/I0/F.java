package I0;

import Z.C0046m;
import android.animation.ValueAnimator;
import com.google.android.material.bottomsheet.BottomSheetBehavior;
import com.google.android.material.textfield.TextInputLayout;

/* JADX INFO: loaded from: classes.dex */
public final class F implements ValueAnimator.AnimatorUpdateListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f290a;
    public final /* synthetic */ Object b;

    public /* synthetic */ F(int i2, Object obj) {
        this.f290a = i2;
        this.b = obj;
    }

    @Override // android.animation.ValueAnimator.AnimatorUpdateListener
    public final void onAnimationUpdate(ValueAnimator valueAnimator) {
        switch (this.f290a) {
            case 0:
                ((TextInputLayout) this.b).v0.k(((Float) valueAnimator.getAnimatedValue()).floatValue());
                break;
            case 1:
                int iFloatValue = (int) (((Float) valueAnimator.getAnimatedValue()).floatValue() * 255.0f);
                C0046m c0046m = (C0046m) this.b;
                c0046m.f800c.setAlpha(iFloatValue);
                c0046m.f801d.setAlpha(iFloatValue);
                c0046m.f814s.invalidate();
                break;
            default:
                float fFloatValue = ((Float) valueAnimator.getAnimatedValue()).floatValue();
                F0.g gVar = ((BottomSheetBehavior) this.b).f1687i;
                if (gVar != null) {
                    gVar.m(fFloatValue);
                }
                break;
        }
    }
}
