package I0;

import K.J;
import android.animation.Animator;
import android.animation.AnimatorSet;
import android.animation.ObjectAnimator;
import android.animation.TimeInterpolator;
import android.animation.ValueAnimator;
import android.content.Context;
import android.content.res.ColorStateList;
import android.graphics.Typeface;
import android.text.TextUtils;
import android.util.Property;
import android.view.View;
import android.view.animation.LinearInterpolator;
import android.widget.EditText;
import android.widget.FrameLayout;
import android.widget.LinearLayout;
import android.widget.TextView;
import com.fortid.cryptowallet.R;
import com.google.android.material.textfield.TextInputLayout;
import java.util.ArrayList;
import java.util.WeakHashMap;
import p013j.C0117c0;

/* JADX INFO: loaded from: classes.dex */
public final class w {

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public ColorStateList f359A;

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public Typeface f360B;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final int f361a;
    public final int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final int f362c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final TimeInterpolator f363d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final TimeInterpolator f364e;
    public final TimeInterpolator f;
    public final Context g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final TextInputLayout f365h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public LinearLayout f366i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public int f367j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public FrameLayout f368k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public AnimatorSet f369l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public final float f370m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public int f371n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public int f372o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public CharSequence f373p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public boolean f374q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public C0117c0 f375r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public CharSequence f376s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public int f377t;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public int f378u;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public ColorStateList f379v;

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public CharSequence f380w;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public boolean f381x;

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public C0117c0 f382y;

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public int f383z;

    public w(TextInputLayout textInputLayout) {
        Context context = textInputLayout.getContext();
        this.g = context;
        this.f365h = textInputLayout;
        this.f370m = context.getResources().getDimensionPixelSize(R.dimen.design_textinput_caption_translate_y);
        this.f361a = A.a.l0(context, R.attr.motionDurationShort4, 217);
        this.b = A.a.l0(context, R.attr.motionDurationMedium4, 167);
        this.f362c = A.a.l0(context, R.attr.motionDurationShort4, 167);
        this.f363d = A.a.m0(context, R.attr.motionEasingEmphasizedDecelerateInterpolator, p018l0.a.f2876d);
        LinearInterpolator linearInterpolator = p018l0.a.f2874a;
        this.f364e = A.a.m0(context, R.attr.motionEasingEmphasizedDecelerateInterpolator, linearInterpolator);
        this.f = A.a.m0(context, R.attr.motionEasingLinearInterpolator, linearInterpolator);
    }

    public final void a(C0117c0 c0117c0, int i2) {
        if (this.f366i == null && this.f368k == null) {
            Context context = this.g;
            LinearLayout linearLayout = new LinearLayout(context);
            this.f366i = linearLayout;
            linearLayout.setOrientation(0);
            LinearLayout linearLayout2 = this.f366i;
            TextInputLayout textInputLayout = this.f365h;
            textInputLayout.addView(linearLayout2, -1, -2);
            this.f368k = new FrameLayout(context);
            this.f366i.addView(this.f368k, new LinearLayout.LayoutParams(0, -2, 1.0f));
            if (textInputLayout.getEditText() != null) {
                b();
            }
        }
        if (i2 == 0 || i2 == 1) {
            this.f368k.setVisibility(0);
            this.f368k.addView(c0117c0);
        } else {
            this.f366i.addView(c0117c0, new LinearLayout.LayoutParams(-2, -2));
        }
        this.f366i.setVisibility(0);
        this.f367j++;
    }

    public final void b() {
        if (this.f366i != null) {
            TextInputLayout textInputLayout = this.f365h;
            if (textInputLayout.getEditText() != null) {
                EditText editText = textInputLayout.getEditText();
                Context context = this.g;
                boolean zX = A.a.X(context);
                LinearLayout linearLayout = this.f366i;
                WeakHashMap weakHashMap = J.f401a;
                int paddingStart = editText.getPaddingStart();
                if (zX) {
                    paddingStart = context.getResources().getDimensionPixelSize(R.dimen.material_helper_text_font_1_3_padding_horizontal);
                }
                int dimensionPixelSize = context.getResources().getDimensionPixelSize(R.dimen.material_helper_text_default_padding_top);
                if (zX) {
                    dimensionPixelSize = context.getResources().getDimensionPixelSize(R.dimen.material_helper_text_font_1_3_padding_top);
                }
                int paddingEnd = editText.getPaddingEnd();
                if (zX) {
                    paddingEnd = context.getResources().getDimensionPixelSize(R.dimen.material_helper_text_font_1_3_padding_horizontal);
                }
                linearLayout.setPaddingRelative(paddingStart, dimensionPixelSize, paddingEnd, 0);
            }
        }
    }

    public final void c() {
        AnimatorSet animatorSet = this.f369l;
        if (animatorSet != null) {
            animatorSet.cancel();
        }
    }

    public final void d(ArrayList arrayList, boolean z2, C0117c0 c0117c0, int i2, int i3, int i4) {
        if (c0117c0 == null || !z2) {
            return;
        }
        if (i2 == i4 || i2 == i3) {
            boolean z3 = i4 == i2;
            ObjectAnimator objectAnimatorOfFloat = ObjectAnimator.ofFloat(c0117c0, (Property<C0117c0, Float>) View.ALPHA, z3 ? 1.0f : 0.0f);
            int i5 = this.f362c;
            objectAnimatorOfFloat.setDuration(z3 ? this.b : i5);
            objectAnimatorOfFloat.setInterpolator(z3 ? this.f364e : this.f);
            if (i2 == i4 && i3 != 0) {
                objectAnimatorOfFloat.setStartDelay(i5);
            }
            arrayList.add(objectAnimatorOfFloat);
            if (i4 != i2 || i3 == 0) {
                return;
            }
            ObjectAnimator objectAnimatorOfFloat2 = ObjectAnimator.ofFloat(c0117c0, (Property<C0117c0, Float>) View.TRANSLATION_Y, -this.f370m, 0.0f);
            objectAnimatorOfFloat2.setDuration(this.f361a);
            objectAnimatorOfFloat2.setInterpolator(this.f363d);
            objectAnimatorOfFloat2.setStartDelay(i5);
            arrayList.add(objectAnimatorOfFloat2);
        }
    }

    public final TextView e(int i2) {
        if (i2 == 1) {
            return this.f375r;
        }
        if (i2 != 2) {
            return null;
        }
        return this.f382y;
    }

    public final void f() {
        this.f373p = null;
        c();
        if (this.f371n == 1) {
            if (!this.f381x || TextUtils.isEmpty(this.f380w)) {
                this.f372o = 0;
            } else {
                this.f372o = 2;
            }
        }
        i(this.f371n, this.f372o, h(this.f375r, ""));
    }

    public final void g(C0117c0 c0117c0, int i2) {
        FrameLayout frameLayout;
        LinearLayout linearLayout = this.f366i;
        if (linearLayout == null) {
            return;
        }
        if ((i2 == 0 || i2 == 1) && (frameLayout = this.f368k) != null) {
            frameLayout.removeView(c0117c0);
        } else {
            linearLayout.removeView(c0117c0);
        }
        int i3 = this.f367j - 1;
        this.f367j = i3;
        LinearLayout linearLayout2 = this.f366i;
        if (i3 == 0) {
            linearLayout2.setVisibility(8);
        }
    }

    public final boolean h(C0117c0 c0117c0, CharSequence charSequence) {
        WeakHashMap weakHashMap = J.f401a;
        TextInputLayout textInputLayout = this.f365h;
        return textInputLayout.isLaidOut() && textInputLayout.isEnabled() && !(this.f372o == this.f371n && c0117c0 != null && TextUtils.equals(c0117c0.getText(), charSequence));
    }

    public final void i(int i2, int i3, boolean z2) {
        TextView textViewE;
        TextView textViewE2;
        if (i2 == i3) {
            return;
        }
        if (z2) {
            AnimatorSet animatorSet = new AnimatorSet();
            this.f369l = animatorSet;
            ArrayList arrayList = new ArrayList();
            d(arrayList, this.f381x, this.f382y, 2, i2, i3);
            d(arrayList, this.f374q, this.f375r, 1, i2, i3);
            int size = arrayList.size();
            long jMax = 0;
            for (int i4 = 0; i4 < size; i4++) {
                Animator animator = (Animator) arrayList.get(i4);
                jMax = Math.max(jMax, animator.getDuration() + animator.getStartDelay());
            }
            ValueAnimator valueAnimatorOfInt = ValueAnimator.ofInt(0, 0);
            valueAnimatorOfInt.setDuration(jMax);
            arrayList.add(0, valueAnimatorOfInt);
            animatorSet.playTogether(arrayList);
            animatorSet.addListener(new u(this, i3, e(i2), i2, e(i3)));
            animatorSet.start();
        } else if (i2 != i3) {
            if (i3 != 0 && (textViewE2 = e(i3)) != null) {
                textViewE2.setVisibility(0);
                textViewE2.setAlpha(1.0f);
            }
            if (i2 != 0 && (textViewE = e(i2)) != null) {
                textViewE.setVisibility(4);
                if (i2 == 1) {
                    textViewE.setText((CharSequence) null);
                }
            }
            this.f371n = i3;
        }
        TextInputLayout textInputLayout = this.f365h;
        textInputLayout.r();
        textInputLayout.u(z2, false);
        textInputLayout.x();
    }
}
