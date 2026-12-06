package com.google.android.material.timepicker;

import android.view.ViewTreeObserver;

/* JADX INFO: loaded from: classes.dex */
public final class b implements ViewTreeObserver.OnPreDrawListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ ClockFaceView f1968a;

    public b(ClockFaceView clockFaceView) {
        this.f1968a = clockFaceView;
    }

    @Override // android.view.ViewTreeObserver.OnPreDrawListener
    public final boolean onPreDraw() {
        ClockFaceView clockFaceView = this.f1968a;
        if (!clockFaceView.isShown()) {
            return true;
        }
        clockFaceView.getViewTreeObserver().removeOnPreDrawListener(this);
        int height = ((clockFaceView.getHeight() / 2) - clockFaceView.f1947s.f1957d) - clockFaceView.f1941A;
        if (height != clockFaceView.f1971q) {
            clockFaceView.f1971q = height;
            clockFaceView.f();
            int i2 = clockFaceView.f1971q;
            ClockHandView clockHandView = clockFaceView.f1947s;
            clockHandView.f1963l = i2;
            clockHandView.invalidate();
        }
        return true;
    }
}
