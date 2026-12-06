package H0;

import android.animation.ValueAnimator;

/* JADX INFO: loaded from: classes.dex */
public final class b implements ValueAnimator.AnimatorUpdateListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f217a;
    public final /* synthetic */ j b;

    public /* synthetic */ b(j jVar, int i2, byte b) {
        this.f217a = i2;
        this.b = jVar;
    }

    @Override // android.animation.ValueAnimator.AnimatorUpdateListener
    public final void onAnimationUpdate(ValueAnimator valueAnimator) {
        j jVar = this.b;
        switch (this.f217a) {
            case 0:
                jVar.f243i.setAlpha(((Float) valueAnimator.getAnimatedValue()).floatValue());
                break;
            case 1:
                float fFloatValue = ((Float) valueAnimator.getAnimatedValue()).floatValue();
                jVar.f243i.setScaleX(fFloatValue);
                jVar.f243i.setScaleY(fFloatValue);
                break;
            case 2:
                int iIntValue = ((Integer) valueAnimator.getAnimatedValue()).intValue();
                U.a aVar = j.f232t;
                jVar.f243i.setTranslationY(iIntValue);
                break;
            default:
                int iIntValue2 = ((Integer) valueAnimator.getAnimatedValue()).intValue();
                U.a aVar2 = j.f232t;
                jVar.f243i.setTranslationY(iIntValue2);
                break;
        }
    }

    public b(j jVar, int i2) {
        this.f217a = 2;
        this.b = jVar;
    }
}
