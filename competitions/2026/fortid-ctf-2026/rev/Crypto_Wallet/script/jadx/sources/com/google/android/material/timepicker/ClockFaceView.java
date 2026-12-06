package com.google.android.material.timepicker;

import K.J;
import android.content.Context;
import android.content.res.ColorStateList;
import android.content.res.Resources;
import android.content.res.TypedArray;
import android.graphics.RadialGradient;
import android.graphics.Rect;
import android.graphics.RectF;
import android.graphics.Shader;
import android.util.AttributeSet;
import android.util.DisplayMetrics;
import android.util.SparseArray;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.view.accessibility.AccessibilityNodeInfo;
import android.widget.TextView;
import com.fortid.cryptowallet.R;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashMap;
import java.util.Iterator;
import java.util.List;
import java.util.Map;
import p036v.m;

/* JADX INFO: loaded from: classes.dex */
class ClockFaceView extends e implements d {

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public final int f1941A;

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public final int f1942B;

    /* JADX INFO: renamed from: C, reason: collision with root package name */
    public final int f1943C;

    /* JADX INFO: renamed from: D, reason: collision with root package name */
    public final int f1944D;

    /* JADX INFO: renamed from: E, reason: collision with root package name */
    public final String[] f1945E;
    public float F;

    /* JADX INFO: renamed from: G, reason: collision with root package name */
    public final ColorStateList f1946G;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public final ClockHandView f1947s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public final Rect f1948t;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public final RectF f1949u;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public final Rect f1950v;

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public final SparseArray f1951w;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public final c f1952x;

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public final int[] f1953y;

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public final float[] f1954z;

    public ClockFaceView(Context context, AttributeSet attributeSet) {
        super(context, attributeSet);
        this.f1948t = new Rect();
        this.f1949u = new RectF();
        this.f1950v = new Rect();
        SparseArray sparseArray = new SparseArray();
        this.f1951w = sparseArray;
        this.f1954z = new float[]{0.0f, 0.9f, 1.0f};
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, p016k0.a.f2841e, R.attr.materialClockStyle, R.style.Widget_MaterialComponents_TimePicker_Clock);
        Resources resources = getResources();
        ColorStateList colorStateListF = A.a.F(context, typedArrayObtainStyledAttributes, 1);
        this.f1946G = colorStateListF;
        LayoutInflater.from(context).inflate(R.layout.material_clockface_view, (ViewGroup) this, true);
        ClockHandView clockHandView = (ClockHandView) findViewById(R.id.material_clock_hand);
        this.f1947s = clockHandView;
        this.f1941A = resources.getDimensionPixelSize(R.dimen.material_clock_hand_padding);
        int colorForState = colorStateListF.getColorForState(new int[]{android.R.attr.state_selected}, colorStateListF.getDefaultColor());
        this.f1953y = new int[]{colorForState, colorForState, colorStateListF.getDefaultColor()};
        clockHandView.f1956c.add(this);
        int defaultColor = A.a.D(context, R.color.material_timepicker_clockface).getDefaultColor();
        ColorStateList colorStateListF2 = A.a.F(context, typedArrayObtainStyledAttributes, 0);
        setBackgroundColor(colorStateListF2 != null ? colorStateListF2.getDefaultColor() : defaultColor);
        getViewTreeObserver().addOnPreDrawListener(new b(this));
        setFocusable(true);
        typedArrayObtainStyledAttributes.recycle();
        this.f1952x = new c(this);
        String[] strArr = new String[12];
        Arrays.fill(strArr, "");
        this.f1945E = strArr;
        LayoutInflater layoutInflaterFrom = LayoutInflater.from(getContext());
        int size = sparseArray.size();
        boolean z2 = false;
        for (int i2 = 0; i2 < Math.max(this.f1945E.length, size); i2++) {
            TextView textView = (TextView) sparseArray.get(i2);
            if (i2 >= this.f1945E.length) {
                removeView(textView);
                sparseArray.remove(i2);
            } else {
                if (textView == null) {
                    textView = (TextView) layoutInflaterFrom.inflate(R.layout.material_clockface_textview, (ViewGroup) this, false);
                    sparseArray.put(i2, textView);
                    addView(textView);
                }
                textView.setText(this.f1945E[i2]);
                textView.setTag(R.id.material_value_index, Integer.valueOf(i2));
                int i3 = (i2 / 12) + 1;
                textView.setTag(R.id.material_clock_level, Integer.valueOf(i3));
                z2 = i3 > 1 ? true : z2;
                J.l(textView, this.f1952x);
                textView.setTextColor(this.f1946G);
            }
        }
        ClockHandView clockHandView2 = this.f1947s;
        if (clockHandView2.b && !z2) {
            clockHandView2.f1964m = 1;
        }
        clockHandView2.b = z2;
        clockHandView2.invalidate();
        this.f1942B = resources.getDimensionPixelSize(R.dimen.material_time_picker_minimum_screen_height);
        this.f1943C = resources.getDimensionPixelSize(R.dimen.material_time_picker_minimum_screen_width);
        this.f1944D = resources.getDimensionPixelSize(R.dimen.material_clock_size);
    }

    @Override // com.google.android.material.timepicker.e
    public final void f() {
        m mVar = new m();
        mVar.b(this);
        HashMap map = new HashMap();
        for (int i2 = 0; i2 < getChildCount(); i2++) {
            View childAt = getChildAt(i2);
            if (childAt.getId() != R.id.circle_center && !"skip".equals(childAt.getTag())) {
                int i3 = (Integer) childAt.getTag(R.id.material_clock_level);
                if (i3 == null) {
                    i3 = 1;
                }
                if (!map.containsKey(i3)) {
                    map.put(i3, new ArrayList());
                }
                ((List) map.get(i3)).add(childAt);
            }
        }
        for (Map.Entry entry : map.entrySet()) {
            List list = (List) entry.getValue();
            int iRound = ((Integer) entry.getKey()).intValue() == 2 ? Math.round(this.f1971q * 0.66f) : this.f1971q;
            Iterator it = list.iterator();
            float size = 0.0f;
            while (it.hasNext()) {
                int id = ((View) it.next()).getId();
                HashMap map2 = mVar.f3456c;
                if (!map2.containsKey(Integer.valueOf(id))) {
                    map2.put(Integer.valueOf(id), new p036v.h());
                }
                p036v.i iVar = ((p036v.h) map2.get(Integer.valueOf(id))).f3377d;
                iVar.f3432w = R.id.circle_center;
                iVar.f3433x = iRound;
                iVar.f3434y = size;
                size += 360.0f / list.size();
            }
        }
        mVar.a(this);
        setConstraintSet(null);
        requestLayout();
        int i4 = 0;
        while (true) {
            SparseArray sparseArray = this.f1951w;
            if (i4 >= sparseArray.size()) {
                return;
            }
            ((TextView) sparseArray.get(i4)).setVisibility(0);
            i4++;
        }
    }

    public final void g() {
        SparseArray sparseArray;
        RectF rectF;
        Rect rect;
        RectF rectF2 = this.f1947s.g;
        float f = Float.MAX_VALUE;
        TextView textView = null;
        int i2 = 0;
        while (true) {
            sparseArray = this.f1951w;
            int size = sparseArray.size();
            rectF = this.f1949u;
            rect = this.f1948t;
            if (i2 >= size) {
                break;
            }
            TextView textView2 = (TextView) sparseArray.get(i2);
            if (textView2 != null) {
                textView2.getHitRect(rect);
                rectF.set(rect);
                rectF.union(rectF2);
                float fHeight = rectF.height() * rectF.width();
                if (fHeight < f) {
                    textView = textView2;
                    f = fHeight;
                }
            }
            i2++;
        }
        for (int i3 = 0; i3 < sparseArray.size(); i3++) {
            TextView textView3 = (TextView) sparseArray.get(i3);
            if (textView3 != null) {
                textView3.setSelected(textView3 == textView);
                textView3.getHitRect(rect);
                rectF.set(rect);
                Rect rect2 = this.f1950v;
                textView3.getLineBounds(0, rect2);
                rectF.inset(rect2.left, rect2.top);
                textView3.getPaint().setShader(RectF.intersects(rectF2, rectF) ? new RadialGradient(rectF2.centerX() - rectF.left, rectF2.centerY() - rectF.top, 0.5f * rectF2.width(), this.f1953y, this.f1954z, Shader.TileMode.CLAMP) : null);
                textView3.invalidate();
            }
        }
    }

    @Override // android.view.View
    public final void onInitializeAccessibilityNodeInfo(AccessibilityNodeInfo accessibilityNodeInfo) {
        super.onInitializeAccessibilityNodeInfo(accessibilityNodeInfo);
        accessibilityNodeInfo.setCollectionInfo(AccessibilityNodeInfo.CollectionInfo.obtain(1, this.f1945E.length, false, 1));
    }

    @Override // androidx.constraintlayout.widget.ConstraintLayout, android.view.ViewGroup, android.view.View
    public final void onLayout(boolean z2, int i2, int i3, int i4, int i5) {
        super.onLayout(z2, i2, i3, i4, i5);
        g();
    }

    @Override // androidx.constraintlayout.widget.ConstraintLayout, android.view.View
    public final void onMeasure(int i2, int i3) {
        DisplayMetrics displayMetrics = getResources().getDisplayMetrics();
        int iMax = (int) (this.f1944D / Math.max(Math.max(this.f1942B / displayMetrics.heightPixels, this.f1943C / displayMetrics.widthPixels), 1.0f));
        int iMakeMeasureSpec = View.MeasureSpec.makeMeasureSpec(iMax, 1073741824);
        setMeasuredDimension(iMax, iMax);
        super.onMeasure(iMakeMeasureSpec, iMakeMeasureSpec);
    }
}
