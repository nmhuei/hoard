package P;

import C.g;
import K.J;
import android.os.Bundle;
import android.view.View;
import android.view.accessibility.AccessibilityManager;
import android.view.accessibility.AccessibilityNodeInfo;
import com.google.android.material.chip.Chip;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class a extends g {

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ b f539c;

    public a(b bVar) {
        this.f539c = bVar;
    }

    /* JADX WARN: Code duplicated, block: B:27:0x004e  */
    @Override // C.g
    public final boolean C(int i2, int i3, Bundle bundle) {
        int i4;
        b bVar = this.f539c;
        Chip chip = bVar.f546i;
        if (i2 == -1) {
            WeakHashMap weakHashMap = J.f401a;
            return chip.performAccessibilityAction(i3, bundle);
        }
        boolean z2 = true;
        if (i3 == 1) {
            return bVar.p(i2);
        }
        if (i3 == 2) {
            return bVar.j(i2);
        }
        boolean z3 = false;
        if (i3 == 64) {
            AccessibilityManager accessibilityManager = bVar.f545h;
            if (accessibilityManager.isEnabled() && accessibilityManager.isTouchExplorationEnabled() && (i4 = bVar.f548k) != i2) {
                if (i4 != Integer.MIN_VALUE) {
                    bVar.f548k = Integer.MIN_VALUE;
                    bVar.f546i.invalidate();
                    bVar.q(i4, 65536);
                }
                bVar.f548k = i2;
                chip.invalidate();
                bVar.q(i2, 32768);
            } else {
                z2 = false;
            }
        } else {
            if (i3 != 128) {
                p035u0.d dVar = (p035u0.d) bVar;
                if (i3 != 16) {
                    return false;
                }
                Chip chip2 = dVar.f3239q;
                if (i2 == 0) {
                    return chip2.performClick();
                }
                if (i2 != 1) {
                    return false;
                }
                chip2.playSoundEffect(0);
                View.OnClickListener onClickListener = chip2.f1741h;
                if (onClickListener != null) {
                    onClickListener.onClick(chip2);
                    z3 = true;
                }
                if (!chip2.f1752s) {
                    return z3;
                }
                chip2.f1751r.q(1, 1);
                return z3;
            }
            if (bVar.f548k == i2) {
                bVar.f548k = Integer.MIN_VALUE;
                chip.invalidate();
                bVar.q(i2, 65536);
            } else {
                z2 = false;
            }
        }
        return z2;
    }

    @Override // C.g
    public final L.g y(int i2) {
        return new L.g(AccessibilityNodeInfo.obtain(this.f539c.n(i2).f493a));
    }

    @Override // C.g
    public final L.g z(int i2) {
        b bVar = this.f539c;
        int i3 = i2 == 2 ? bVar.f548k : bVar.f549l;
        if (i3 == Integer.MIN_VALUE) {
            return null;
        }
        return y(i3);
    }
}
