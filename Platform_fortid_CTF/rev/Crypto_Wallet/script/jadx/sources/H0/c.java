package H0;

import K.J;
import android.accessibilityservice.AccessibilityServiceInfo;
import android.animation.ValueAnimator;
import android.os.Handler;
import android.os.Message;
import android.view.ViewGroup;
import android.view.accessibility.AccessibilityManager;
import com.google.android.material.snackbar.BaseTransientBottomBar$Behavior;
import java.util.List;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class c implements Handler.Callback {
    /* JADX WARN: Code duplicated, block: B:22:0x0094  */
    @Override // android.os.Handler.Callback
    public final boolean handleMessage(Message message) {
        List<AccessibilityServiceInfo> enabledAccessibilityServiceList;
        int i2 = message.what;
        if (i2 == 0) {
            j jVar = (j) message.obj;
            i iVar = jVar.f243i;
            if (iVar.getParent() == null) {
                ViewGroup.LayoutParams layoutParams = iVar.getLayoutParams();
                if (layoutParams instanceof p039x.d) {
                    p039x.d dVar = (p039x.d) layoutParams;
                    BaseTransientBottomBar$Behavior baseTransientBottomBar$Behavior = new BaseTransientBottomBar$Behavior();
                    C.g gVar = baseTransientBottomBar$Behavior.f1864i;
                    gVar.getClass();
                    gVar.b = jVar.f253s;
                    baseTransientBottomBar$Behavior.b = new e(jVar);
                    p039x.a aVar = dVar.f3469a;
                    if (aVar != baseTransientBottomBar$Behavior) {
                        if (aVar != null) {
                            aVar.e();
                        }
                        dVar.f3469a = baseTransientBottomBar$Behavior;
                        dVar.b = true;
                    }
                    dVar.g = 80;
                }
                iVar.f231k = true;
                jVar.g.addView(iVar);
                iVar.f231k = false;
                jVar.e();
                iVar.setVisibility(4);
            }
            WeakHashMap weakHashMap = J.f401a;
            if (iVar.isLaidOut()) {
                jVar.d();
            } else {
                jVar.f251q = true;
            }
            return true;
        }
        if (i2 != 1) {
            return false;
        }
        j jVar2 = (j) message.obj;
        int i3 = message.arg1;
        AccessibilityManager accessibilityManager = jVar2.f252r;
        if (accessibilityManager != null && ((enabledAccessibilityServiceList = accessibilityManager.getEnabledAccessibilityServiceList(1)) == null || !enabledAccessibilityServiceList.isEmpty())) {
            jVar2.b();
        } else {
            i iVar2 = jVar2.f243i;
            if (iVar2.getVisibility() != 0) {
                jVar2.b();
            } else if (iVar2.getAnimationMode() == 1) {
                ValueAnimator valueAnimatorOfFloat = ValueAnimator.ofFloat(1.0f, 0.0f);
                valueAnimatorOfFloat.setInterpolator(jVar2.f240d);
                valueAnimatorOfFloat.addUpdateListener(new b(jVar2, 0, (byte) 0));
                valueAnimatorOfFloat.setDuration(jVar2.b);
                valueAnimatorOfFloat.addListener(new a(jVar2, i3, 0));
                valueAnimatorOfFloat.start();
            } else {
                ValueAnimator valueAnimator = new ValueAnimator();
                int height = iVar2.getHeight();
                ViewGroup.LayoutParams layoutParams2 = iVar2.getLayoutParams();
                if (layoutParams2 instanceof ViewGroup.MarginLayoutParams) {
                    height += ((ViewGroup.MarginLayoutParams) layoutParams2).bottomMargin;
                }
                valueAnimator.setIntValues(0, height);
                valueAnimator.setInterpolator(jVar2.f241e);
                valueAnimator.setDuration(jVar2.f239c);
                valueAnimator.addListener(new a(jVar2, i3, 2));
                valueAnimator.addUpdateListener(new b(jVar2, 3, (byte) 0));
                valueAnimator.start();
            }
        }
        return true;
    }
}
