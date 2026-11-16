package I0;

import K.L;
import android.animation.Animator;
import android.animation.AnimatorListenerAdapter;
import android.content.res.ColorStateList;
import android.view.View;
import androidx.appcompat.widget.ActionBarOverlayLayout;
import com.google.android.material.behavior.HideBottomViewOnScrollBehavior;
import java.util.ArrayList;

/* JADX INFO: loaded from: classes.dex */
public final class m extends AnimatorListenerAdapter {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f313a;
    public final /* synthetic */ Object b;

    public /* synthetic */ m(int i2, Object obj) {
        this.f313a = i2;
        this.b = obj;
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorListener
    public void onAnimationCancel(Animator animator) {
        switch (this.f313a) {
            case 1:
                ((L) this.b).b();
                break;
            case 4:
                ActionBarOverlayLayout actionBarOverlayLayout = (ActionBarOverlayLayout) this.b;
                actionBarOverlayLayout.f1053w = null;
                actionBarOverlayLayout.f1040j = false;
                break;
            default:
                super.onAnimationCancel(animator);
                break;
        }
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorListener
    public final void onAnimationEnd(Animator animator) {
        switch (this.f313a) {
            case 0:
                n nVar = (n) this.b;
                nVar.q();
                nVar.f325r.start();
                break;
            case 1:
                ((L) this.b).a();
                break;
            case 2:
                ((p005d0.m) this.b).m();
                animator.removeListener(this);
                break;
            case 3:
                p007e0.f fVar = (p007e0.f) this.b;
                ArrayList arrayList = new ArrayList(fVar.f2255e);
                int size = arrayList.size();
                for (int i2 = 0; i2 < size; i2++) {
                    ColorStateList colorStateList = ((p033t0.a) arrayList.get(i2)).b.f3191o;
                    if (colorStateList != null) {
                        fVar.setTintList(colorStateList);
                    }
                }
                break;
            case 4:
                ActionBarOverlayLayout actionBarOverlayLayout = (ActionBarOverlayLayout) this.b;
                actionBarOverlayLayout.f1053w = null;
                actionBarOverlayLayout.f1040j = false;
                break;
            default:
                ((HideBottomViewOnScrollBehavior) this.b).f1647h = null;
                break;
        }
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorListener
    public void onAnimationStart(Animator animator) {
        switch (this.f313a) {
            case 1:
                ((L) this.b).c();
                break;
            case 2:
            default:
                super.onAnimationStart(animator);
                break;
            case 3:
                p007e0.f fVar = (p007e0.f) this.b;
                ArrayList arrayList = new ArrayList(fVar.f2255e);
                int size = arrayList.size();
                for (int i2 = 0; i2 < size; i2++) {
                    p033t0.c cVar = ((p033t0.a) arrayList.get(i2)).b;
                    ColorStateList colorStateList = cVar.f3191o;
                    if (colorStateList != null) {
                        fVar.setTint(colorStateList.getColorForState(cVar.f3195s, colorStateList.getDefaultColor()));
                    }
                }
                break;
        }
    }

    public m(L l2, View view) {
        this.f313a = 1;
        this.b = l2;
    }
}
