package H0;

import android.animation.AnimatorSet;
import android.animation.ValueAnimator;
import android.content.Context;
import android.graphics.Point;
import android.graphics.Rect;
import android.os.Build;
import android.util.Log;
import android.view.Display;
import android.view.ViewGroup;
import android.view.ViewParent;
import android.view.WindowManager;

/* JADX INFO: loaded from: classes.dex */
public final class d implements Runnable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f218a;
    public final /* synthetic */ j b;

    public /* synthetic */ d(j jVar, int i2) {
        this.f218a = i2;
        this.b = jVar;
    }

    @Override // java.lang.Runnable
    public final void run() {
        Rect rect;
        j jVar = this.b;
        switch (this.f218a) {
            case 0:
                if (jVar.f243i != null) {
                    Context context = jVar.f242h;
                    int i2 = p044z0.k.f3579d;
                    WindowManager windowManager = (WindowManager) context.getSystemService("window");
                    if (Build.VERSION.SDK_INT >= 30) {
                        rect = windowManager.getCurrentWindowMetrics().getBounds();
                    } else {
                        Display defaultDisplay = windowManager.getDefaultDisplay();
                        Point point = new Point();
                        defaultDisplay.getRealSize(point);
                        rect = new Rect();
                        rect.right = point.x;
                        rect.bottom = point.y;
                    }
                    int iHeight = rect.height();
                    int[] iArr = new int[2];
                    i iVar = jVar.f243i;
                    iVar.getLocationInWindow(iArr);
                    int height = (iHeight - (iVar.getHeight() + iArr[1])) + ((int) iVar.getTranslationY());
                    int i3 = jVar.f249o;
                    if (height < i3) {
                        ViewGroup.LayoutParams layoutParams = iVar.getLayoutParams();
                        if (!(layoutParams instanceof ViewGroup.MarginLayoutParams)) {
                            Log.w(j.f237y, "Unable to apply gesture inset because layout params are not MarginLayoutParams");
                        } else {
                            int i4 = jVar.f249o;
                            jVar.f250p = i4;
                            ViewGroup.MarginLayoutParams marginLayoutParams = (ViewGroup.MarginLayoutParams) layoutParams;
                            marginLayoutParams.bottomMargin = (i4 - height) + marginLayoutParams.bottomMargin;
                            iVar.requestLayout();
                        }
                    } else {
                        jVar.f250p = i3;
                    }
                }
                break;
            case 1:
                jVar.b();
                break;
            default:
                i iVar2 = jVar.f243i;
                if (iVar2 != null) {
                    ViewParent parent = iVar2.getParent();
                    i iVar3 = jVar.f243i;
                    if (parent != null) {
                        iVar3.setVisibility(0);
                    }
                    if (iVar3.getAnimationMode() != 1) {
                        int height2 = iVar3.getHeight();
                        ViewGroup.LayoutParams layoutParams2 = iVar3.getLayoutParams();
                        if (layoutParams2 instanceof ViewGroup.MarginLayoutParams) {
                            height2 += ((ViewGroup.MarginLayoutParams) layoutParams2).bottomMargin;
                        }
                        iVar3.setTranslationY(height2);
                        ValueAnimator valueAnimator = new ValueAnimator();
                        valueAnimator.setIntValues(height2, 0);
                        valueAnimator.setInterpolator(jVar.f241e);
                        valueAnimator.setDuration(jVar.f239c);
                        valueAnimator.addListener(new a(jVar, 1));
                        valueAnimator.addUpdateListener(new b(jVar, height2));
                        valueAnimator.start();
                    } else {
                        ValueAnimator valueAnimatorOfFloat = ValueAnimator.ofFloat(0.0f, 1.0f);
                        valueAnimatorOfFloat.setInterpolator(jVar.f240d);
                        valueAnimatorOfFloat.addUpdateListener(new b(jVar, 0, (byte) 0));
                        ValueAnimator valueAnimatorOfFloat2 = ValueAnimator.ofFloat(0.8f, 1.0f);
                        valueAnimatorOfFloat2.setInterpolator(jVar.f);
                        valueAnimatorOfFloat2.addUpdateListener(new b(jVar, 1, (byte) 0));
                        AnimatorSet animatorSet = new AnimatorSet();
                        animatorSet.playTogether(valueAnimatorOfFloat, valueAnimatorOfFloat2);
                        animatorSet.setDuration(jVar.f238a);
                        animatorSet.addListener(new a(jVar, 3));
                        animatorSet.start();
                    }
                    break;
                }
                break;
        }
    }
}
