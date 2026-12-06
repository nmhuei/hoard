package H0;

import K.C0010b;
import android.os.Bundle;
import android.view.View;
import android.view.accessibility.AccessibilityEvent;
import android.view.accessibility.AccessibilityNodeInfo;
import com.fortid.cryptowallet.R;
import com.google.android.material.button.MaterialButton;
import com.google.android.material.button.MaterialButtonToggleGroup;
import com.google.android.material.internal.CheckableImageButton;
import com.google.android.material.internal.NavigationMenuItemView;

/* JADX INFO: loaded from: classes.dex */
public final class f extends C0010b {

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final /* synthetic */ int f220d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final /* synthetic */ Object f221e;

    public /* synthetic */ f(int i2, Object obj) {
        this.f220d = i2;
        this.f221e = obj;
    }

    @Override // K.C0010b
    public void c(View view, AccessibilityEvent accessibilityEvent) {
        switch (this.f220d) {
            case 3:
                super.c(view, accessibilityEvent);
                accessibilityEvent.setChecked(((CheckableImageButton) this.f221e).f1831d);
                break;
            default:
                super.c(view, accessibilityEvent);
                break;
        }
    }

    @Override // K.C0010b
    public final void d(View view, L.g gVar) {
        Object obj = this.f221e;
        View.AccessibilityDelegate accessibilityDelegate = this.f438a;
        switch (this.f220d) {
            case 0:
                AccessibilityNodeInfo accessibilityNodeInfo = gVar.f493a;
                accessibilityDelegate.onInitializeAccessibilityNodeInfo(view, accessibilityNodeInfo);
                gVar.a(1048576);
                accessibilityNodeInfo.setDismissable(true);
                break;
            case 1:
                AccessibilityNodeInfo accessibilityNodeInfo2 = gVar.f493a;
                accessibilityDelegate.onInitializeAccessibilityNodeInfo(view, accessibilityNodeInfo2);
                com.google.android.material.datepicker.k kVar = (com.google.android.material.datepicker.k) obj;
                accessibilityNodeInfo2.setHintText(kVar.f1784e0.getVisibility() == 0 ? kVar.C().getResources().getString(R.string.mtrl_picker_toggle_to_year_selection) : kVar.C().getResources().getString(R.string.mtrl_picker_toggle_to_day_selection));
                break;
            case 2:
                accessibilityDelegate.onInitializeAccessibilityNodeInfo(view, gVar.f493a);
                int i2 = MaterialButtonToggleGroup.f1719k;
                MaterialButtonToggleGroup materialButtonToggleGroup = (MaterialButtonToggleGroup) obj;
                materialButtonToggleGroup.getClass();
                int i3 = -1;
                if (view instanceof MaterialButton) {
                    int i4 = 0;
                    for (int i5 = 0; i5 < materialButtonToggleGroup.getChildCount(); i5++) {
                        if (materialButtonToggleGroup.getChildAt(i5) == view) {
                            i3 = i4;
                        } else {
                            if ((materialButtonToggleGroup.getChildAt(i5) instanceof MaterialButton) && materialButtonToggleGroup.c(i5)) {
                                i4++;
                            }
                        }
                    }
                }
                gVar.h(C.g.B(((MaterialButton) view).f1716o, 0, 1, i3, 1));
                break;
            case 3:
                AccessibilityNodeInfo accessibilityNodeInfo3 = gVar.f493a;
                accessibilityDelegate.onInitializeAccessibilityNodeInfo(view, accessibilityNodeInfo3);
                CheckableImageButton checkableImageButton = (CheckableImageButton) obj;
                accessibilityNodeInfo3.setCheckable(checkableImageButton.f1832e);
                accessibilityNodeInfo3.setChecked(checkableImageButton.f1831d);
                break;
            default:
                AccessibilityNodeInfo accessibilityNodeInfo4 = gVar.f493a;
                accessibilityDelegate.onInitializeAccessibilityNodeInfo(view, accessibilityNodeInfo4);
                accessibilityNodeInfo4.setCheckable(((NavigationMenuItemView) obj).f1841x);
                break;
        }
    }

    @Override // K.C0010b
    public boolean g(View view, int i2, Bundle bundle) {
        switch (this.f220d) {
            case 0:
                if (i2 != 1048576) {
                    return super.g(view, i2, bundle);
                }
                ((k) ((j) this.f221e)).a(3);
                return true;
            default:
                return super.g(view, i2, bundle);
        }
    }
}
