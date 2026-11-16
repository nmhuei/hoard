package I0;

import K.J;
import android.animation.TimeInterpolator;
import android.animation.ValueAnimator;
import android.graphics.drawable.Drawable;
import android.view.MotionEvent;
import android.view.View;
import android.view.accessibility.AccessibilityEvent;
import android.view.accessibility.AccessibilityManager;
import android.view.accessibility.AccessibilityNodeInfo;
import android.widget.AutoCompleteTextView;
import android.widget.EditText;
import android.widget.Spinner;
import com.fortid.cryptowallet.R;
import com.google.android.material.textfield.TextInputLayout;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class n extends t {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final int f314e;
    public final int f;
    public final TimeInterpolator g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public AutoCompleteTextView f315h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final ViewOnClickListenerC0000a f316i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final ViewOnFocusChangeListenerC0001b f317j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final l f318k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public boolean f319l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public boolean f320m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public boolean f321n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public long f322o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public AccessibilityManager f323p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public ValueAnimator f324q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public ValueAnimator f325r;

    public n(s sVar) {
        super(sVar);
        int i2 = 1;
        this.f316i = new ViewOnClickListenerC0000a(i2, this);
        this.f317j = new ViewOnFocusChangeListenerC0001b(this, i2);
        this.f318k = new l(this);
        this.f322o = Long.MAX_VALUE;
        this.f = A.a.l0(sVar.getContext(), R.attr.motionDurationShort3, 67);
        this.f314e = A.a.l0(sVar.getContext(), R.attr.motionDurationShort3, 50);
        this.g = A.a.m0(sVar.getContext(), R.attr.motionEasingLinearInterpolator, p018l0.a.f2874a);
    }

    @Override // I0.t
    public final void a() {
        if (this.f323p.isTouchExplorationEnabled() && A.a.V(this.f315h) && !this.f353d.hasFocus()) {
            this.f315h.dismissDropDown();
        }
        this.f315h.post(new G0.f(2, this));
    }

    @Override // I0.t
    public final int c() {
        return R.string.exposed_dropdown_menu_content_description;
    }

    @Override // I0.t
    public final int d() {
        return R.drawable.mtrl_dropdown_arrow;
    }

    @Override // I0.t
    public final View.OnFocusChangeListener e() {
        return this.f317j;
    }

    @Override // I0.t
    public final View.OnClickListener f() {
        return this.f316i;
    }

    @Override // I0.t
    public final l h() {
        return this.f318k;
    }

    @Override // I0.t
    public final boolean i(int i2) {
        return i2 != 0;
    }

    @Override // I0.t
    public final boolean j() {
        return this.f319l;
    }

    @Override // I0.t
    public final boolean l() {
        return this.f321n;
    }

    @Override // I0.t
    public final void m(EditText editText) {
        if (!(editText instanceof AutoCompleteTextView)) {
            throw new RuntimeException("EditText needs to be an AutoCompleteTextView if an Exposed Dropdown Menu is being used.");
        }
        AutoCompleteTextView autoCompleteTextView = (AutoCompleteTextView) editText;
        this.f315h = autoCompleteTextView;
        autoCompleteTextView.setOnTouchListener(new View.OnTouchListener() { // from class: I0.j
            @Override // android.view.View.OnTouchListener
            public final boolean onTouch(View view, MotionEvent motionEvent) {
                n nVar = this.f310a;
                nVar.getClass();
                if (motionEvent.getAction() == 1) {
                    long jCurrentTimeMillis = System.currentTimeMillis() - nVar.f322o;
                    if (jCurrentTimeMillis < 0 || jCurrentTimeMillis > 300) {
                        nVar.f320m = false;
                    }
                    nVar.u();
                    nVar.f320m = true;
                    nVar.f322o = System.currentTimeMillis();
                }
                return false;
            }
        });
        this.f315h.setOnDismissListener(new AutoCompleteTextView.OnDismissListener() { // from class: I0.k
            @Override // android.widget.AutoCompleteTextView.OnDismissListener
            public final void onDismiss() {
                n nVar = this.f311a;
                nVar.f320m = true;
                nVar.f322o = System.currentTimeMillis();
                nVar.t(false);
            }
        });
        this.f315h.setThreshold(0);
        TextInputLayout textInputLayout = this.f351a;
        textInputLayout.setErrorIconDrawable((Drawable) null);
        if (!A.a.V(editText) && this.f323p.isTouchExplorationEnabled()) {
            WeakHashMap weakHashMap = J.f401a;
            this.f353d.setImportantForAccessibility(2);
        }
        textInputLayout.setEndIconVisible(true);
    }

    @Override // I0.t
    public final void n(L.g gVar) {
        boolean zV = A.a.V(this.f315h);
        AccessibilityNodeInfo accessibilityNodeInfo = gVar.f493a;
        if (!zV) {
            accessibilityNodeInfo.setClassName(Spinner.class.getName());
        }
        if (accessibilityNodeInfo.isShowingHintText()) {
            accessibilityNodeInfo.setHintText(null);
        }
    }

    @Override // I0.t
    public final void o(AccessibilityEvent accessibilityEvent) {
        if (!this.f323p.isEnabled() || A.a.V(this.f315h)) {
            return;
        }
        boolean z2 = (accessibilityEvent.getEventType() == 32768 || accessibilityEvent.getEventType() == 8) && this.f321n && !this.f315h.isPopupShowing();
        if (accessibilityEvent.getEventType() == 1 || z2) {
            u();
            this.f320m = true;
            this.f322o = System.currentTimeMillis();
        }
    }

    @Override // I0.t
    public final void r() {
        int i2 = 0;
        ValueAnimator valueAnimatorOfFloat = ValueAnimator.ofFloat(0.0f, 1.0f);
        TimeInterpolator timeInterpolator = this.g;
        valueAnimatorOfFloat.setInterpolator(timeInterpolator);
        valueAnimatorOfFloat.setDuration(this.f);
        valueAnimatorOfFloat.addUpdateListener(new C0008i(i2, this));
        this.f325r = valueAnimatorOfFloat;
        ValueAnimator valueAnimatorOfFloat2 = ValueAnimator.ofFloat(1.0f, 0.0f);
        valueAnimatorOfFloat2.setInterpolator(timeInterpolator);
        valueAnimatorOfFloat2.setDuration(this.f314e);
        valueAnimatorOfFloat2.addUpdateListener(new C0008i(i2, this));
        this.f324q = valueAnimatorOfFloat2;
        valueAnimatorOfFloat2.addListener(new m(0, this));
        this.f323p = (AccessibilityManager) this.f352c.getSystemService("accessibility");
    }

    @Override // I0.t
    public final void s() {
        AutoCompleteTextView autoCompleteTextView = this.f315h;
        if (autoCompleteTextView != null) {
            autoCompleteTextView.setOnTouchListener(null);
            this.f315h.setOnDismissListener(null);
        }
    }

    public final void t(boolean z2) {
        if (this.f321n != z2) {
            this.f321n = z2;
            this.f325r.cancel();
            this.f324q.start();
        }
    }

    public final void u() {
        if (this.f315h == null) {
            return;
        }
        long jCurrentTimeMillis = System.currentTimeMillis() - this.f322o;
        if (jCurrentTimeMillis < 0 || jCurrentTimeMillis > 300) {
            this.f320m = false;
        }
        if (this.f320m) {
            this.f320m = false;
            return;
        }
        t(!this.f321n);
        if (!this.f321n) {
            this.f315h.dismissDropDown();
        } else {
            this.f315h.requestFocus();
            this.f315h.showDropDown();
        }
    }
}
