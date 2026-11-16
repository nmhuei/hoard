package I0;

import android.animation.ValueAnimator;
import android.view.View;
import p006e.J;

/* JADX INFO: renamed from: I0.i, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final /* synthetic */ class C0008i implements ValueAnimator.AnimatorUpdateListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f309a;
    public final /* synthetic */ Object b;

    public /* synthetic */ C0008i(int i2, Object obj) {
        this.f309a = i2;
        this.b = obj;
    }

    @Override // android.animation.ValueAnimator.AnimatorUpdateListener
    public final void onAnimationUpdate(ValueAnimator valueAnimator) {
        switch (this.f309a) {
            case 0:
                n nVar = (n) this.b;
                nVar.getClass();
                nVar.f353d.setAlpha(((Float) valueAnimator.getAnimatedValue()).floatValue());
                break;
            case 1:
                ((View) ((J) ((C.g) this.b).b).f2103j.getParent()).invalidate();
                break;
            default:
                r0.c cVar = (r0.c) this.b;
                cVar.getClass();
                float fFloatValue = ((Float) valueAnimator.getAnimatedValue()).floatValue();
                cVar.f2974j.setAlpha((int) (255.0f * fFloatValue));
                cVar.f2988x = fFloatValue;
                break;
        }
    }

    public /* synthetic */ C0008i(C.g gVar, View view) {
        this.f309a = 1;
        this.b = gVar;
    }
}
