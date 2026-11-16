package K;

import android.animation.ValueAnimator;
import android.os.Build;
import android.view.View;
import android.view.animation.PathInterpolator;
import java.util.Collections;

/* JADX INFO: loaded from: classes.dex */
public final class M implements ValueAnimator.AnimatorUpdateListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ V f406a;
    public final /* synthetic */ h0 b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ h0 f407c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final /* synthetic */ int f408d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final /* synthetic */ View f409e;

    public M(V v2, h0 h0Var, h0 h0Var2, int i2, View view) {
        this.f406a = v2;
        this.b = h0Var;
        this.f407c = h0Var2;
        this.f408d = i2;
        this.f409e = view;
    }

    @Override // android.animation.ValueAnimator.AnimatorUpdateListener
    public final void onAnimationUpdate(ValueAnimator valueAnimator) {
        Z x2;
        float animatedFraction = valueAnimator.getAnimatedFraction();
        V v2 = this.f406a;
        v2.f421a.d(animatedFraction);
        float fB = v2.f421a.b();
        PathInterpolator pathInterpolator = P.f413e;
        int i2 = Build.VERSION.SDK_INT;
        h0 h0Var = this.b;
        if (i2 >= 30) {
            x2 = new Y(h0Var);
        } else {
            x2 = i2 >= 29 ? new X(h0Var) : new W(h0Var);
        }
        int i3 = 1;
        while (i3 <= 256) {
            int i4 = this.f408d & i3;
            f0 f0Var = h0Var.f456a;
            if (i4 == 0) {
                x2.c(i3, f0Var.f(i3));
            } else {
                C.d dVarF = f0Var.f(i3);
                C.d dVarF2 = this.f407c.f456a.f(i3);
                float f = 1.0f - fB;
                x2.c(i3, h0.e(dVarF, (int) (((double) ((dVarF.f45a - dVarF2.f45a) * f)) + 0.5d), (int) (((double) ((dVarF.b - dVarF2.b) * f)) + 0.5d), (int) (((double) ((dVarF.f46c - dVarF2.f46c) * f)) + 0.5d), (int) (((double) ((dVarF.f47d - dVarF2.f47d) * f)) + 0.5d)));
            }
            i3 <<= 1;
            fB = fB;
            v2 = v2;
        }
        P.g(this.f409e, x2.b(), Collections.singletonList(v2));
    }
}
