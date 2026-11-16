package com.google.android.material.timepicker;

import K.J;
import android.animation.ValueAnimator;
import android.content.Context;
import android.content.res.Resources;
import android.content.res.TypedArray;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.graphics.RectF;
import android.util.AttributeSet;
import android.util.TypedValue;
import android.view.MotionEvent;
import android.view.View;
import android.view.ViewConfiguration;
import com.fortid.cryptowallet.R;
import java.util.ArrayList;
import java.util.Iterator;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
class ClockHandView extends View {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final ValueAnimator f1955a;
    public boolean b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final ArrayList f1956c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final int f1957d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final float f1958e;
    public final Paint f;
    public final RectF g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final int f1959h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public float f1960i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public boolean f1961j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public double f1962k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public int f1963l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public int f1964m;

    public ClockHandView(Context context, AttributeSet attributeSet) {
        super(context, attributeSet, R.attr.materialClockStyle);
        this.f1955a = new ValueAnimator();
        this.f1956c = new ArrayList();
        Paint paint = new Paint();
        this.f = paint;
        this.g = new RectF();
        this.f1964m = 1;
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, p016k0.a.f, R.attr.materialClockStyle, R.style.Widget_MaterialComponents_TimePicker_Clock);
        A.a.l0(context, R.attr.motionDurationLong2, 200);
        A.a.m0(context, R.attr.motionEasingEmphasizedInterpolator, p018l0.a.b);
        this.f1963l = typedArrayObtainStyledAttributes.getDimensionPixelSize(1, 0);
        this.f1957d = typedArrayObtainStyledAttributes.getDimensionPixelSize(2, 0);
        Resources resources = getResources();
        this.f1959h = resources.getDimensionPixelSize(R.dimen.material_clock_hand_stroke_width);
        this.f1958e = resources.getDimensionPixelSize(R.dimen.material_clock_hand_center_dot_radius);
        int color = typedArrayObtainStyledAttributes.getColor(0, 0);
        paint.setAntiAlias(true);
        paint.setColor(color);
        b(0.0f);
        ViewConfiguration.get(context).getScaledTouchSlop();
        WeakHashMap weakHashMap = J.f401a;
        setImportantForAccessibility(2);
        typedArrayObtainStyledAttributes.recycle();
    }

    public final int a(int i2) {
        return i2 == 2 ? Math.round(this.f1963l * 0.66f) : this.f1963l;
    }

    public final void b(float f) {
        ValueAnimator valueAnimator = this.f1955a;
        if (valueAnimator != null) {
            valueAnimator.cancel();
        }
        float f2 = f % 360.0f;
        this.f1960i = f2;
        this.f1962k = Math.toRadians(f2 - 90.0f);
        int height = getHeight() / 2;
        int width = getWidth() / 2;
        float fA = a(this.f1964m);
        float fCos = (((float) Math.cos(this.f1962k)) * fA) + width;
        float fSin = (fA * ((float) Math.sin(this.f1962k))) + height;
        float f3 = this.f1957d;
        this.g.set(fCos - f3, fSin - f3, fCos + f3, fSin + f3);
        Iterator it = this.f1956c.iterator();
        while (it.hasNext()) {
            ClockFaceView clockFaceView = (ClockFaceView) ((d) it.next());
            if (Math.abs(clockFaceView.F - f2) > 0.001f) {
                clockFaceView.F = f2;
                clockFaceView.g();
            }
        }
        invalidate();
    }

    @Override // android.view.View
    public final void onDraw(Canvas canvas) {
        super.onDraw(canvas);
        int height = getHeight() / 2;
        int width = getWidth() / 2;
        int iA = a(this.f1964m);
        float f = width;
        float f2 = iA;
        float fCos = (((float) Math.cos(this.f1962k)) * f2) + f;
        float f3 = height;
        float fSin = (f2 * ((float) Math.sin(this.f1962k))) + f3;
        Paint paint = this.f;
        paint.setStrokeWidth(0.0f);
        int i2 = this.f1957d;
        canvas.drawCircle(fCos, fSin, i2, paint);
        double dSin = Math.sin(this.f1962k);
        double d2 = iA - i2;
        paint.setStrokeWidth(this.f1959h);
        canvas.drawLine(f, f3, width + ((int) (Math.cos(this.f1962k) * d2)), height + ((int) (d2 * dSin)), paint);
        canvas.drawCircle(f, f3, this.f1958e, paint);
    }

    @Override // android.view.View
    public final void onLayout(boolean z2, int i2, int i3, int i4, int i5) {
        super.onLayout(z2, i2, i3, i4, i5);
        if (this.f1955a.isRunning()) {
            return;
        }
        b(this.f1960i);
    }

    @Override // android.view.View
    public final boolean onTouchEvent(MotionEvent motionEvent) {
        boolean z2;
        boolean z3;
        int actionMasked = motionEvent.getActionMasked();
        float x2 = motionEvent.getX();
        float y2 = motionEvent.getY();
        boolean z4 = false;
        if (actionMasked == 0) {
            this.f1961j = false;
            z2 = true;
            z3 = false;
        } else if (actionMasked == 1 || actionMasked == 2) {
            z3 = this.f1961j;
            if (this.b) {
                this.f1964m = ((float) Math.hypot((double) (x2 - ((float) (getWidth() / 2))), (double) (y2 - ((float) (getHeight() / 2))))) <= ((float) a(2)) + TypedValue.applyDimension(1, (float) 12, getContext().getResources().getDisplayMetrics()) ? 2 : 1;
            }
            z2 = false;
        } else {
            z3 = false;
            z2 = false;
        }
        boolean z5 = this.f1961j;
        int degrees = (int) Math.toDegrees(Math.atan2(y2 - (getHeight() / 2), x2 - (getWidth() / 2)));
        int i2 = degrees + 90;
        if (i2 < 0) {
            i2 = degrees + 450;
        }
        float f = i2;
        boolean z6 = this.f1960i != f;
        if (z2 && z6) {
            z4 = true;
        } else if (z6 || z3) {
            b(f);
            z4 = true;
        }
        this.f1961j = z5 | z4;
        return true;
    }
}
