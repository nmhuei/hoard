package I0;

import android.animation.AnimatorSet;
import android.animation.TimeInterpolator;
import android.animation.ValueAnimator;
import android.view.View;
import android.widget.EditText;
import com.fortid.cryptowallet.R;
import com.google.android.material.internal.CheckableImageButton;

/* JADX INFO: renamed from: I0.e, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0004e extends t {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final int f298e;
    public final int f;
    public final TimeInterpolator g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final TimeInterpolator f299h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public EditText f300i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final ViewOnClickListenerC0000a f301j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final ViewOnFocusChangeListenerC0001b f302k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public AnimatorSet f303l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public ValueAnimator f304m;

    public C0004e(s sVar) {
        super(sVar);
        this.f301j = new ViewOnClickListenerC0000a(0, this);
        this.f302k = new ViewOnFocusChangeListenerC0001b(this, 0);
        this.f298e = A.a.l0(sVar.getContext(), R.attr.motionDurationShort3, 100);
        this.f = A.a.l0(sVar.getContext(), R.attr.motionDurationShort3, 150);
        this.g = A.a.m0(sVar.getContext(), R.attr.motionEasingLinearInterpolator, p018l0.a.f2874a);
        this.f299h = A.a.m0(sVar.getContext(), R.attr.motionEasingEmphasizedInterpolator, p018l0.a.f2876d);
    }

    @Override // I0.t
    public final void a() {
        if (this.b.f344p != null) {
            return;
        }
        t(u());
    }

    @Override // I0.t
    public final int c() {
        return R.string.clear_text_end_icon_content_description;
    }

    @Override // I0.t
    public final int d() {
        return R.drawable.mtrl_ic_cancel;
    }

    @Override // I0.t
    public final View.OnFocusChangeListener e() {
        return this.f302k;
    }

    @Override // I0.t
    public final View.OnClickListener f() {
        return this.f301j;
    }

    @Override // I0.t
    public final View.OnFocusChangeListener g() {
        return this.f302k;
    }

    @Override // I0.t
    public final void m(EditText editText) {
        this.f300i = editText;
        this.f351a.setEndIconVisible(u());
    }

    @Override // I0.t
    public final void p(boolean z2) {
        if (this.b.f344p == null) {
            return;
        }
        t(z2);
    }

    @Override // I0.t
    public final void r() {
        final int i2 = 1;
        final int i3 = 0;
        ValueAnimator valueAnimatorOfFloat = ValueAnimator.ofFloat(0.8f, 1.0f);
        valueAnimatorOfFloat.setInterpolator(this.f299h);
        valueAnimatorOfFloat.setDuration(this.f);
        valueAnimatorOfFloat.addUpdateListener(new ValueAnimator.AnimatorUpdateListener(this) { // from class: I0.c
            public final /* synthetic */ C0004e b;

            {
                this.b = this;
            }

            @Override // android.animation.ValueAnimator.AnimatorUpdateListener
            public final void onAnimationUpdate(ValueAnimator valueAnimator) {
                switch (i2) {
                    case 0:
                        C0004e c0004e = this.b;
                        c0004e.getClass();
                        c0004e.f353d.setAlpha(((Float) valueAnimator.getAnimatedValue()).floatValue());
                        break;
                    default:
                        C0004e c0004e2 = this.b;
                        c0004e2.getClass();
                        float fFloatValue = ((Float) valueAnimator.getAnimatedValue()).floatValue();
                        CheckableImageButton checkableImageButton = c0004e2.f353d;
                        checkableImageButton.setScaleX(fFloatValue);
                        checkableImageButton.setScaleY(fFloatValue);
                        break;
                }
            }
        });
        ValueAnimator valueAnimatorOfFloat2 = ValueAnimator.ofFloat(0.0f, 1.0f);
        TimeInterpolator timeInterpolator = this.g;
        valueAnimatorOfFloat2.setInterpolator(timeInterpolator);
        int i4 = this.f298e;
        valueAnimatorOfFloat2.setDuration(i4);
        valueAnimatorOfFloat2.addUpdateListener(new ValueAnimator.AnimatorUpdateListener(this) { // from class: I0.c
            public final /* synthetic */ C0004e b;

            {
                this.b = this;
            }

            @Override // android.animation.ValueAnimator.AnimatorUpdateListener
            public final void onAnimationUpdate(ValueAnimator valueAnimator) {
                switch (i3) {
                    case 0:
                        C0004e c0004e = this.b;
                        c0004e.getClass();
                        c0004e.f353d.setAlpha(((Float) valueAnimator.getAnimatedValue()).floatValue());
                        break;
                    default:
                        C0004e c0004e2 = this.b;
                        c0004e2.getClass();
                        float fFloatValue = ((Float) valueAnimator.getAnimatedValue()).floatValue();
                        CheckableImageButton checkableImageButton = c0004e2.f353d;
                        checkableImageButton.setScaleX(fFloatValue);
                        checkableImageButton.setScaleY(fFloatValue);
                        break;
                }
            }
        });
        AnimatorSet animatorSet = new AnimatorSet();
        this.f303l = animatorSet;
        animatorSet.playTogether(valueAnimatorOfFloat, valueAnimatorOfFloat2);
        this.f303l.addListener(new C0003d(this, i3));
        ValueAnimator valueAnimatorOfFloat3 = ValueAnimator.ofFloat(1.0f, 0.0f);
        valueAnimatorOfFloat3.setInterpolator(timeInterpolator);
        valueAnimatorOfFloat3.setDuration(i4);
        valueAnimatorOfFloat3.addUpdateListener(new ValueAnimator.AnimatorUpdateListener(this) { // from class: I0.c
            public final /* synthetic */ C0004e b;

            {
                this.b = this;
            }

            @Override // android.animation.ValueAnimator.AnimatorUpdateListener
            public final void onAnimationUpdate(ValueAnimator valueAnimator) {
                switch (i3) {
                    case 0:
                        C0004e c0004e = this.b;
                        c0004e.getClass();
                        c0004e.f353d.setAlpha(((Float) valueAnimator.getAnimatedValue()).floatValue());
                        break;
                    default:
                        C0004e c0004e2 = this.b;
                        c0004e2.getClass();
                        float fFloatValue = ((Float) valueAnimator.getAnimatedValue()).floatValue();
                        CheckableImageButton checkableImageButton = c0004e2.f353d;
                        checkableImageButton.setScaleX(fFloatValue);
                        checkableImageButton.setScaleY(fFloatValue);
                        break;
                }
            }
        });
        this.f304m = valueAnimatorOfFloat3;
        valueAnimatorOfFloat3.addListener(new C0003d(this, i2));
    }

    @Override // I0.t
    public final void s() {
        EditText editText = this.f300i;
        if (editText != null) {
            editText.post(new G0.f(1, this));
        }
    }

    public final void t(boolean z2) {
        boolean z3 = this.b.d() == z2;
        if (z2 && !this.f303l.isRunning()) {
            this.f304m.cancel();
            this.f303l.start();
            if (z3) {
                this.f303l.end();
                return;
            }
            return;
        }
        if (z2) {
            return;
        }
        this.f303l.cancel();
        this.f304m.start();
        if (z3) {
            this.f304m.end();
        }
    }

    public final boolean u() {
        EditText editText = this.f300i;
        return editText != null && (editText.hasFocus() || this.f353d.hasFocus()) && this.f300i.getText().length() > 0;
    }
}
