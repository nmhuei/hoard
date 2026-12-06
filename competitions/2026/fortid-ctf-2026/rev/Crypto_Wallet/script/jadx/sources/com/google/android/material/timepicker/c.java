package com.google.android.material.timepicker;

import K.C0010b;
import android.os.Bundle;
import android.os.SystemClock;
import android.view.MotionEvent;
import android.view.View;
import android.view.accessibility.AccessibilityNodeInfo;
import com.fortid.cryptowallet.R;

/* JADX INFO: loaded from: classes.dex */
public final class c extends C0010b {

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final /* synthetic */ ClockFaceView f1969d;

    public c(ClockFaceView clockFaceView) {
        this.f1969d = clockFaceView;
    }

    @Override // K.C0010b
    public final void d(View view, L.g gVar) {
        View.AccessibilityDelegate accessibilityDelegate = this.f438a;
        AccessibilityNodeInfo accessibilityNodeInfo = gVar.f493a;
        accessibilityDelegate.onInitializeAccessibilityNodeInfo(view, accessibilityNodeInfo);
        int iIntValue = ((Integer) view.getTag(R.id.material_value_index)).intValue();
        if (iIntValue > 0) {
            accessibilityNodeInfo.setTraversalAfter((View) this.f1969d.f1951w.get(iIntValue - 1));
        }
        gVar.h(C.g.B(view.isSelected(), 0, 1, iIntValue, 1));
        accessibilityNodeInfo.setClickable(true);
        gVar.b(L.e.f484e);
    }

    @Override // K.C0010b
    public final boolean g(View view, int i2, Bundle bundle) {
        if (i2 != 16) {
            return super.g(view, i2, bundle);
        }
        long jUptimeMillis = SystemClock.uptimeMillis();
        ClockFaceView clockFaceView = this.f1969d;
        view.getHitRect(clockFaceView.f1948t);
        float fCenterX = clockFaceView.f1948t.centerX();
        float fCenterY = clockFaceView.f1948t.centerY();
        clockFaceView.f1947s.onTouchEvent(MotionEvent.obtain(jUptimeMillis, jUptimeMillis, 0, fCenterX, fCenterY, 0));
        clockFaceView.f1947s.onTouchEvent(MotionEvent.obtain(jUptimeMillis, jUptimeMillis, 1, fCenterX, fCenterY, 0));
        return true;
    }
}
