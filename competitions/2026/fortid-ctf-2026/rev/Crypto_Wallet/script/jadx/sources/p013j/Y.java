package p013j;

import G.a;
import K.AbstractC0026s;
import K.C0018j;
import K.J;
import X.d;
import android.content.Context;
import android.content.res.ColorStateList;
import android.content.res.Resources;
import android.content.res.TypedArray;
import android.graphics.PorterDuff;
import android.graphics.Typeface;
import android.graphics.drawable.Drawable;
import android.os.Build;
import android.text.TextUtils;
import android.text.method.PasswordTransformationMethod;
import android.util.AttributeSet;
import android.util.DisplayMetrics;
import android.util.TypedValue;
import android.view.inputmethod.EditorInfo;
import android.view.inputmethod.InputConnection;
import android.widget.TextView;
import java.lang.ref.WeakReference;
import java.util.Arrays;

/* JADX INFO: loaded from: classes.dex */
public final class Y {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final TextView f2677a;
    public T0 b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public T0 f2678c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public T0 f2679d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public T0 f2680e;
    public T0 f;
    public T0 g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public T0 f2681h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final C0127h0 f2682i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public int f2683j = 0;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public int f2684k = -1;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public Typeface f2685l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public boolean f2686m;

    public Y(TextView textView) {
        this.f2677a = textView;
        this.f2682i = new C0127h0(textView);
    }

    public static T0 c(Context context, C0151u c0151u, int i2) {
        ColorStateList colorStateListF;
        synchronized (c0151u) {
            colorStateListF = c0151u.f2794a.f(context, i2);
        }
        if (colorStateListF == null) {
            return null;
        }
        T0 t1 = new T0();
        t1.f2671d = true;
        t1.f2669a = colorStateListF;
        return t1;
    }

    public static void h(EditorInfo editorInfo, InputConnection inputConnection, TextView textView) {
        int i2 = Build.VERSION.SDK_INT;
        if (i2 >= 30 || inputConnection == null) {
            return;
        }
        CharSequence text = textView.getText();
        if (i2 >= 30) {
            a.e(editorInfo, text);
            return;
        }
        text.getClass();
        if (i2 >= 30) {
            a.e(editorInfo, text);
            return;
        }
        int i3 = editorInfo.initialSelStart;
        int i4 = editorInfo.initialSelEnd;
        int i5 = i3 > i4 ? i4 : i3;
        if (i3 <= i4) {
            i3 = i4;
        }
        int length = text.length();
        if (i5 < 0 || i3 > length) {
            A.a.v0(editorInfo, null, 0, 0);
            return;
        }
        int i6 = editorInfo.inputType & 4095;
        if (i6 == 129 || i6 == 225 || i6 == 18) {
            A.a.v0(editorInfo, null, 0, 0);
            return;
        }
        if (length <= 2048) {
            A.a.v0(editorInfo, text, i5, i3);
            return;
        }
        int i7 = i3 - i5;
        int i8 = i7 > 1024 ? 0 : i7;
        int i9 = 2048 - i8;
        int iMin = Math.min(text.length() - i3, i9 - Math.min(i5, (int) (((double) i9) * 0.8d)));
        int iMin2 = Math.min(i5, i9 - iMin);
        int i10 = i5 - iMin2;
        if (Character.isLowSurrogate(text.charAt(i10))) {
            i10++;
            iMin2--;
        }
        if (Character.isHighSurrogate(text.charAt((i3 + iMin) - 1))) {
            iMin--;
        }
        int i11 = iMin2 + i8;
        A.a.v0(editorInfo, i8 != i7 ? TextUtils.concat(text.subSequence(i10, i10 + iMin2), text.subSequence(i3, iMin + i3)) : text.subSequence(i10, i11 + iMin + i10), iMin2, i11);
    }

    public final void a(Drawable drawable, T0 t1) {
        if (drawable == null || t1 == null) {
            return;
        }
        C0151u.e(drawable, t1, this.f2677a.getDrawableState());
    }

    public final void b() {
        T0 t1 = this.b;
        TextView textView = this.f2677a;
        if (t1 != null || this.f2678c != null || this.f2679d != null || this.f2680e != null) {
            Drawable[] compoundDrawables = textView.getCompoundDrawables();
            a(compoundDrawables[0], this.b);
            a(compoundDrawables[1], this.f2678c);
            a(compoundDrawables[2], this.f2679d);
            a(compoundDrawables[3], this.f2680e);
        }
        if (this.f == null && this.g == null) {
            return;
        }
        Drawable[] compoundDrawablesRelative = textView.getCompoundDrawablesRelative();
        a(compoundDrawablesRelative[0], this.f);
        a(compoundDrawablesRelative[2], this.g);
    }

    public final ColorStateList d() {
        T0 t1 = this.f2681h;
        if (t1 != null) {
            return t1.f2669a;
        }
        return null;
    }

    public final PorterDuff.Mode e() {
        T0 t1 = this.f2681h;
        if (t1 != null) {
            return t1.b;
        }
        return null;
    }

    public final void f(AttributeSet attributeSet, int i2) {
        boolean z2;
        boolean z3;
        String string;
        String string2;
        int i3;
        int i4;
        int i5;
        float dimensionPixelSize;
        ColorStateList colorStateList;
        int resourceId;
        int i6;
        int resourceId2;
        int i7;
        TextView textView = this.f2677a;
        Context context = textView.getContext();
        C0151u c0151uA = C0151u.a();
        int[] iArr = p004d.a.f1981h;
        C0018j c0018jQ = C0018j.q(context, attributeSet, iArr, i2);
        J.k(textView, textView.getContext(), iArr, attributeSet, (TypedArray) c0018jQ.f460c, i2);
        TypedArray typedArray = (TypedArray) c0018jQ.f460c;
        int resourceId3 = typedArray.getResourceId(0, -1);
        if (typedArray.hasValue(3)) {
            this.b = c(context, c0151uA, typedArray.getResourceId(3, 0));
        }
        if (typedArray.hasValue(1)) {
            this.f2678c = c(context, c0151uA, typedArray.getResourceId(1, 0));
        }
        if (typedArray.hasValue(4)) {
            this.f2679d = c(context, c0151uA, typedArray.getResourceId(4, 0));
        }
        if (typedArray.hasValue(2)) {
            this.f2680e = c(context, c0151uA, typedArray.getResourceId(2, 0));
        }
        if (typedArray.hasValue(5)) {
            this.f = c(context, c0151uA, typedArray.getResourceId(5, 0));
        }
        if (typedArray.hasValue(6)) {
            this.g = c(context, c0151uA, typedArray.getResourceId(6, 0));
        }
        c0018jQ.s();
        boolean z4 = textView.getTransformationMethod() instanceof PasswordTransformationMethod;
        int[] iArr2 = p004d.a.f1995v;
        if (resourceId3 != -1) {
            TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(resourceId3, iArr2);
            C0018j c0018j = new C0018j(context, typedArrayObtainStyledAttributes);
            if (z4 || !typedArrayObtainStyledAttributes.hasValue(14)) {
                z2 = false;
                z3 = false;
            } else {
                z2 = typedArrayObtainStyledAttributes.getBoolean(14, false);
                z3 = true;
            }
            n(context, c0018j);
            if (typedArrayObtainStyledAttributes.hasValue(15)) {
                string2 = typedArrayObtainStyledAttributes.getString(15);
                i7 = 13;
            } else {
                i7 = 13;
                string2 = null;
            }
            string = typedArrayObtainStyledAttributes.hasValue(i7) ? typedArrayObtainStyledAttributes.getString(i7) : null;
            c0018j.s();
        } else {
            z2 = false;
            z3 = false;
            string = null;
            string2 = null;
        }
        TypedArray typedArrayObtainStyledAttributes2 = context.obtainStyledAttributes(attributeSet, iArr2, i2, 0);
        C0018j c0018j2 = new C0018j(context, typedArrayObtainStyledAttributes2);
        if (!z4 && typedArrayObtainStyledAttributes2.hasValue(14)) {
            z2 = typedArrayObtainStyledAttributes2.getBoolean(14, false);
            z3 = true;
        }
        boolean z5 = z2;
        int i8 = Build.VERSION.SDK_INT;
        if (typedArrayObtainStyledAttributes2.hasValue(15)) {
            string2 = typedArrayObtainStyledAttributes2.getString(15);
        }
        if (typedArrayObtainStyledAttributes2.hasValue(13)) {
            string = typedArrayObtainStyledAttributes2.getString(13);
        }
        if (i8 >= 28 && typedArrayObtainStyledAttributes2.hasValue(0) && typedArrayObtainStyledAttributes2.getDimensionPixelSize(0, -1) == 0) {
            textView.setTextSize(0, 0.0f);
        }
        n(context, c0018j2);
        c0018j2.s();
        if (!z4 && z3) {
            textView.setAllCaps(z5);
        }
        Typeface typeface = this.f2685l;
        if (typeface != null) {
            if (this.f2684k == -1) {
                textView.setTypeface(typeface, this.f2683j);
            } else {
                textView.setTypeface(typeface);
            }
        }
        if (string != null) {
            W.d(textView, string);
        }
        if (string2 != null) {
            V.b(textView, V.a(string2));
        }
        int[] iArr3 = p004d.a.f1982i;
        C0127h0 c0127h0 = this.f2682i;
        Context context2 = c0127h0.f2727j;
        TypedArray typedArrayObtainStyledAttributes3 = context2.obtainStyledAttributes(attributeSet, iArr3, i2, 0);
        TextView textView2 = c0127h0.f2726i;
        J.k(textView2, textView2.getContext(), iArr3, attributeSet, typedArrayObtainStyledAttributes3, i2);
        if (typedArrayObtainStyledAttributes3.hasValue(5)) {
            c0127h0.f2721a = typedArrayObtainStyledAttributes3.getInt(5, 0);
        }
        float dimension = typedArrayObtainStyledAttributes3.hasValue(4) ? typedArrayObtainStyledAttributes3.getDimension(4, -1.0f) : -1.0f;
        float dimension2 = typedArrayObtainStyledAttributes3.hasValue(2) ? typedArrayObtainStyledAttributes3.getDimension(2, -1.0f) : -1.0f;
        float dimension3 = typedArrayObtainStyledAttributes3.hasValue(1) ? typedArrayObtainStyledAttributes3.getDimension(1, -1.0f) : -1.0f;
        if (typedArrayObtainStyledAttributes3.hasValue(3) && (resourceId2 = typedArrayObtainStyledAttributes3.getResourceId(3, 0)) > 0) {
            TypedArray typedArrayObtainTypedArray = typedArrayObtainStyledAttributes3.getResources().obtainTypedArray(resourceId2);
            int length = typedArrayObtainTypedArray.length();
            int[] iArr4 = new int[length];
            if (length > 0) {
                for (int i9 = 0; i9 < length; i9++) {
                    iArr4[i9] = typedArrayObtainTypedArray.getDimensionPixelSize(i9, -1);
                }
                c0127h0.f = C0127h0.b(iArr4);
                c0127h0.i();
            }
            typedArrayObtainTypedArray.recycle();
        }
        typedArrayObtainStyledAttributes3.recycle();
        if (!c0127h0.j()) {
            c0127h0.f2721a = 0;
        } else if (c0127h0.f2721a == 1) {
            if (!c0127h0.g) {
                DisplayMetrics displayMetrics = context2.getResources().getDisplayMetrics();
                if (dimension2 == -1.0f) {
                    i6 = 2;
                    dimension2 = TypedValue.applyDimension(2, 12.0f, displayMetrics);
                } else {
                    i6 = 2;
                }
                if (dimension3 == -1.0f) {
                    dimension3 = TypedValue.applyDimension(i6, 112.0f, displayMetrics);
                }
                if (dimension == -1.0f) {
                    dimension = 1.0f;
                }
                c0127h0.k(dimension2, dimension3, dimension);
            }
            c0127h0.h();
        }
        if (i1.f2733c && c0127h0.f2721a != 0) {
            int[] iArr5 = c0127h0.f;
            if (iArr5.length > 0) {
                if (W.a(textView) != -1.0f) {
                    W.b(textView, Math.round(c0127h0.f2723d), Math.round(c0127h0.f2724e), Math.round(c0127h0.f2722c), 0);
                } else {
                    W.c(textView, iArr5, 0);
                }
            }
        }
        TypedArray typedArrayObtainStyledAttributes4 = context.obtainStyledAttributes(attributeSet, iArr3);
        int resourceId4 = typedArrayObtainStyledAttributes4.getResourceId(8, -1);
        Drawable drawableB = resourceId4 != -1 ? c0151uA.b(context, resourceId4) : null;
        int resourceId5 = typedArrayObtainStyledAttributes4.getResourceId(13, -1);
        Drawable drawableB2 = resourceId5 != -1 ? c0151uA.b(context, resourceId5) : null;
        int resourceId6 = typedArrayObtainStyledAttributes4.getResourceId(9, -1);
        Drawable drawableB3 = resourceId6 != -1 ? c0151uA.b(context, resourceId6) : null;
        int resourceId7 = typedArrayObtainStyledAttributes4.getResourceId(6, -1);
        Drawable drawableB4 = resourceId7 != -1 ? c0151uA.b(context, resourceId7) : null;
        int resourceId8 = typedArrayObtainStyledAttributes4.getResourceId(10, -1);
        Drawable drawableB5 = resourceId8 != -1 ? c0151uA.b(context, resourceId8) : null;
        int resourceId9 = typedArrayObtainStyledAttributes4.getResourceId(7, -1);
        Drawable drawableB6 = resourceId9 != -1 ? c0151uA.b(context, resourceId9) : null;
        if (drawableB5 != null || drawableB6 != null) {
            Drawable[] compoundDrawablesRelative = textView.getCompoundDrawablesRelative();
            if (drawableB5 == null) {
                drawableB5 = compoundDrawablesRelative[0];
            }
            if (drawableB2 == null) {
                drawableB2 = compoundDrawablesRelative[1];
            }
            if (drawableB6 == null) {
                drawableB6 = compoundDrawablesRelative[2];
            }
            if (drawableB4 == null) {
                drawableB4 = compoundDrawablesRelative[3];
            }
            textView.setCompoundDrawablesRelativeWithIntrinsicBounds(drawableB5, drawableB2, drawableB6, drawableB4);
        } else if (drawableB != null || drawableB2 != null || drawableB3 != null || drawableB4 != null) {
            Drawable[] compoundDrawablesRelative2 = textView.getCompoundDrawablesRelative();
            Drawable drawable = compoundDrawablesRelative2[0];
            if (drawable == null && compoundDrawablesRelative2[2] == null) {
                Drawable[] compoundDrawables = textView.getCompoundDrawables();
                if (drawableB == null) {
                    drawableB = compoundDrawables[0];
                }
                if (drawableB2 == null) {
                    drawableB2 = compoundDrawables[1];
                }
                if (drawableB3 == null) {
                    drawableB3 = compoundDrawables[2];
                }
                if (drawableB4 == null) {
                    drawableB4 = compoundDrawables[3];
                }
                textView.setCompoundDrawablesWithIntrinsicBounds(drawableB, drawableB2, drawableB3, drawableB4);
            } else {
                if (drawableB2 == null) {
                    drawableB2 = compoundDrawablesRelative2[1];
                }
                if (drawableB4 == null) {
                    drawableB4 = compoundDrawablesRelative2[3];
                }
                textView.setCompoundDrawablesRelativeWithIntrinsicBounds(drawable, drawableB2, compoundDrawablesRelative2[2], drawableB4);
            }
        }
        if (typedArrayObtainStyledAttributes4.hasValue(11)) {
            if (!typedArrayObtainStyledAttributes4.hasValue(11) || (resourceId = typedArrayObtainStyledAttributes4.getResourceId(11, 0)) == 0 || (colorStateList = A.a.D(context, resourceId)) == null) {
                colorStateList = typedArrayObtainStyledAttributes4.getColorStateList(11);
            }
            textView.setCompoundDrawableTintList(colorStateList);
        }
        if (typedArrayObtainStyledAttributes4.hasValue(12)) {
            i3 = -1;
            textView.setCompoundDrawableTintMode(AbstractC0137m0.b(typedArrayObtainStyledAttributes4.getInt(12, -1), null));
        } else {
            i3 = -1;
        }
        int dimensionPixelSize2 = typedArrayObtainStyledAttributes4.getDimensionPixelSize(15, i3);
        int dimensionPixelSize3 = typedArrayObtainStyledAttributes4.getDimensionPixelSize(18, i3);
        if (typedArrayObtainStyledAttributes4.hasValue(19)) {
            TypedValue typedValuePeekValue = typedArrayObtainStyledAttributes4.peekValue(19);
            if (typedValuePeekValue == null || typedValuePeekValue.type != 5) {
                i4 = -1;
                dimensionPixelSize = typedArrayObtainStyledAttributes4.getDimensionPixelSize(19, -1);
                i5 = -1;
            } else {
                int i10 = typedValuePeekValue.data;
                int i11 = i10 & 15;
                dimensionPixelSize = TypedValue.complexToFloat(i10);
                i5 = i11;
                i4 = -1;
            }
        } else {
            i4 = -1;
            i5 = -1;
            dimensionPixelSize = -1.0f;
        }
        typedArrayObtainStyledAttributes4.recycle();
        if (dimensionPixelSize2 != i4) {
            A.a.q0(textView, dimensionPixelSize2);
        }
        if (dimensionPixelSize3 != i4) {
            A.a.s0(textView, dimensionPixelSize3);
        }
        if (dimensionPixelSize != -1.0f) {
            if (i5 == i4) {
                A.a.t0(textView, (int) dimensionPixelSize);
            } else if (Build.VERSION.SDK_INT >= 34) {
                AbstractC0026s.h(textView, i5, dimensionPixelSize);
            } else {
                A.a.t0(textView, Math.round(TypedValue.applyDimension(i5, dimensionPixelSize, textView.getResources().getDisplayMetrics())));
            }
        }
    }

    public final void g(Context context, int i2) {
        String string;
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(i2, p004d.a.f1995v);
        C0018j c0018j = new C0018j(context, typedArrayObtainStyledAttributes);
        boolean zHasValue = typedArrayObtainStyledAttributes.hasValue(14);
        TextView textView = this.f2677a;
        if (zHasValue) {
            textView.setAllCaps(typedArrayObtainStyledAttributes.getBoolean(14, false));
        }
        if (typedArrayObtainStyledAttributes.hasValue(0) && typedArrayObtainStyledAttributes.getDimensionPixelSize(0, -1) == 0) {
            textView.setTextSize(0, 0.0f);
        }
        n(context, c0018j);
        if (typedArrayObtainStyledAttributes.hasValue(13) && (string = typedArrayObtainStyledAttributes.getString(13)) != null) {
            W.d(textView, string);
        }
        c0018j.s();
        Typeface typeface = this.f2685l;
        if (typeface != null) {
            textView.setTypeface(typeface, this.f2683j);
        }
    }

    public final void i(int i2, int i3, int i4, int i5) {
        C0127h0 c0127h0 = this.f2682i;
        if (c0127h0.j()) {
            DisplayMetrics displayMetrics = c0127h0.f2727j.getResources().getDisplayMetrics();
            c0127h0.k(TypedValue.applyDimension(i5, i2, displayMetrics), TypedValue.applyDimension(i5, i3, displayMetrics), TypedValue.applyDimension(i5, i4, displayMetrics));
            if (c0127h0.h()) {
                c0127h0.a();
            }
        }
    }

    public final void j(int[] iArr, int i2) {
        C0127h0 c0127h0 = this.f2682i;
        if (c0127h0.j()) {
            int length = iArr.length;
            if (length > 0) {
                int[] iArrCopyOf = new int[length];
                if (i2 == 0) {
                    iArrCopyOf = Arrays.copyOf(iArr, length);
                } else {
                    DisplayMetrics displayMetrics = c0127h0.f2727j.getResources().getDisplayMetrics();
                    for (int i3 = 0; i3 < length; i3++) {
                        iArrCopyOf[i3] = Math.round(TypedValue.applyDimension(i2, iArr[i3], displayMetrics));
                    }
                }
                c0127h0.f = C0127h0.b(iArrCopyOf);
                if (!c0127h0.i()) {
                    throw new IllegalArgumentException("None of the preset sizes is valid: " + Arrays.toString(iArr));
                }
            } else {
                c0127h0.g = false;
            }
            if (c0127h0.h()) {
                c0127h0.a();
            }
        }
    }

    public final void k(int i2) {
        C0127h0 c0127h0 = this.f2682i;
        if (c0127h0.j()) {
            if (i2 == 0) {
                c0127h0.f2721a = 0;
                c0127h0.f2723d = -1.0f;
                c0127h0.f2724e = -1.0f;
                c0127h0.f2722c = -1.0f;
                c0127h0.f = new int[0];
                c0127h0.b = false;
                return;
            }
            if (i2 != 1) {
                throw new IllegalArgumentException(d.d("Unknown auto-size text type: ", i2));
            }
            DisplayMetrics displayMetrics = c0127h0.f2727j.getResources().getDisplayMetrics();
            c0127h0.k(TypedValue.applyDimension(2, 12.0f, displayMetrics), TypedValue.applyDimension(2, 112.0f, displayMetrics), 1.0f);
            if (c0127h0.h()) {
                c0127h0.a();
            }
        }
    }

    public final void l(ColorStateList colorStateList) {
        if (this.f2681h == null) {
            this.f2681h = new T0();
        }
        T0 t1 = this.f2681h;
        t1.f2669a = colorStateList;
        t1.f2671d = colorStateList != null;
        this.b = t1;
        this.f2678c = t1;
        this.f2679d = t1;
        this.f2680e = t1;
        this.f = t1;
        this.g = t1;
    }

    public final void m(PorterDuff.Mode mode) {
        if (this.f2681h == null) {
            this.f2681h = new T0();
        }
        T0 t1 = this.f2681h;
        t1.b = mode;
        t1.f2670c = mode != null;
        this.b = t1;
        this.f2678c = t1;
        this.f2679d = t1;
        this.f2680e = t1;
        this.f = t1;
        this.g = t1;
    }

    public final void n(Context context, C0018j c0018j) {
        String string;
        int i2 = this.f2683j;
        TypedArray typedArray = (TypedArray) c0018j.f460c;
        this.f2683j = typedArray.getInt(2, i2);
        int i3 = Build.VERSION.SDK_INT;
        if (i3 >= 28) {
            int i4 = typedArray.getInt(11, -1);
            this.f2684k = i4;
            if (i4 != -1) {
                this.f2683j &= 2;
            }
        }
        if (!typedArray.hasValue(10) && !typedArray.hasValue(12)) {
            if (typedArray.hasValue(1)) {
                this.f2686m = false;
                int i5 = typedArray.getInt(1, 1);
                if (i5 == 1) {
                    this.f2685l = Typeface.SANS_SERIF;
                    return;
                } else if (i5 == 2) {
                    this.f2685l = Typeface.SERIF;
                    return;
                } else {
                    if (i5 != 3) {
                        return;
                    }
                    this.f2685l = Typeface.MONOSPACE;
                    return;
                }
            }
            return;
        }
        this.f2685l = null;
        int i6 = typedArray.hasValue(12) ? 12 : 10;
        int i7 = this.f2684k;
        int i8 = this.f2683j;
        if (!context.isRestricted()) {
            try {
                Typeface typefaceJ = c0018j.j(i6, this.f2683j, new T(this, i7, i8, new WeakReference(this.f2677a)));
                if (typefaceJ != null) {
                    if (i3 < 28 || this.f2684k == -1) {
                        this.f2685l = typefaceJ;
                    } else {
                        this.f2685l = X.a(Typeface.create(typefaceJ, 0), this.f2684k, (this.f2683j & 2) != 0);
                    }
                }
                this.f2686m = this.f2685l == null;
            } catch (Resources.NotFoundException | UnsupportedOperationException unused) {
            }
        }
        if (this.f2685l != null || (string = typedArray.getString(i6)) == null) {
            return;
        }
        if (Build.VERSION.SDK_INT < 28 || this.f2684k == -1) {
            this.f2685l = Typeface.create(string, this.f2683j);
        } else {
            this.f2685l = X.a(Typeface.create(string, 0), this.f2684k, (this.f2683j & 2) != 0);
        }
    }
}
