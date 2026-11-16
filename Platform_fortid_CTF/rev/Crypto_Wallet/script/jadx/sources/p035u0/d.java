package p035u0;

import L.e;
import L.g;
import P.b;
import android.graphics.Rect;
import android.text.TextUtils;
import android.view.accessibility.AccessibilityNodeInfo;
import com.fortid.cryptowallet.R;
import com.google.android.material.chip.Chip;
import java.util.ArrayList;

/* JADX INFO: loaded from: classes.dex */
public final class d extends b {

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public final /* synthetic */ Chip f3239q;

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public d(Chip chip, Chip chip2) {
        super(chip2);
        this.f3239q = chip;
    }

    @Override // P.b
    public final void l(ArrayList arrayList) {
        boolean z2 = false;
        arrayList.add(0);
        Rect rect = Chip.f1737w;
        Chip chip = this.f3239q;
        if (chip.c()) {
            f fVar = chip.f1740e;
            if (fVar != null && fVar.f3255K) {
                z2 = true;
            }
            if (!z2 || chip.f1741h == null) {
                return;
            }
            arrayList.add(1);
        }
    }

    @Override // P.b
    public final void o(int i2, g gVar) {
        AccessibilityNodeInfo accessibilityNodeInfo = gVar.f493a;
        if (i2 != 1) {
            accessibilityNodeInfo.setContentDescription("");
            accessibilityNodeInfo.setBoundsInParent(Chip.f1737w);
            return;
        }
        Chip chip = this.f3239q;
        CharSequence closeIconContentDescription = chip.getCloseIconContentDescription();
        if (closeIconContentDescription != null) {
            accessibilityNodeInfo.setContentDescription(closeIconContentDescription);
        } else {
            CharSequence text = chip.getText();
            accessibilityNodeInfo.setContentDescription(chip.getContext().getString(R.string.mtrl_chip_close_icon_content_description, TextUtils.isEmpty(text) ? "" : text).trim());
        }
        accessibilityNodeInfo.setBoundsInParent(chip.getCloseIconTouchBoundsInt());
        gVar.b(e.f484e);
        accessibilityNodeInfo.setEnabled(chip.isEnabled());
    }
}
