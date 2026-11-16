package a0;

import K.C0018j;
import K.J;
import android.content.Context;
import android.content.res.ColorStateList;
import android.content.res.Resources;
import android.content.res.TypedArray;
import android.graphics.PorterDuff;
import android.graphics.drawable.Drawable;
import android.os.Bundle;
import android.os.Parcelable;
import android.util.AttributeSet;
import android.widget.CompoundButton;
import android.widget.TextView;
import p013j.AbstractC0137m0;
import p013j.C0147s;

/* JADX INFO: loaded from: classes.dex */
public final class e {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public boolean f883a;
    public boolean b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public boolean f884c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final Object f885d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public Parcelable f886e;
    public Object f;

    public /* synthetic */ e(TextView textView) {
        this.f886e = null;
        this.f = null;
        this.f883a = false;
        this.b = false;
        this.f885d = textView;
    }

    public void a() {
        CompoundButton compoundButton = (CompoundButton) this.f885d;
        Drawable buttonDrawable = compoundButton.getButtonDrawable();
        if (buttonDrawable != null) {
            if (this.f883a || this.b) {
                Drawable drawableMutate = buttonDrawable.mutate();
                if (this.f883a) {
                    drawableMutate.setTintList((ColorStateList) this.f886e);
                }
                if (this.b) {
                    drawableMutate.setTintMode((PorterDuff.Mode) this.f);
                }
                if (drawableMutate.isStateful()) {
                    drawableMutate.setState(compoundButton.getDrawableState());
                }
                compoundButton.setButtonDrawable(drawableMutate);
            }
        }
    }

    public void b() {
        C0147s c0147s = (C0147s) this.f885d;
        Drawable checkMarkDrawable = c0147s.getCheckMarkDrawable();
        if (checkMarkDrawable != null) {
            if (this.f883a || this.b) {
                Drawable drawableMutate = checkMarkDrawable.mutate();
                if (this.f883a) {
                    drawableMutate.setTintList((ColorStateList) this.f886e);
                }
                if (this.b) {
                    drawableMutate.setTintMode((PorterDuff.Mode) this.f);
                }
                if (drawableMutate.isStateful()) {
                    drawableMutate.setState(c0147s.getDrawableState());
                }
                c0147s.setCheckMarkDrawable(drawableMutate);
            }
        }
    }

    public Bundle c(String str) {
        if (!this.b) {
            throw new IllegalStateException("You can consumeRestoredStateForKey only after super.onCreate of corresponding component");
        }
        Bundle bundle = (Bundle) this.f886e;
        if (bundle == null) {
            return null;
        }
        Bundle bundle2 = bundle.getBundle(str);
        Bundle bundle3 = (Bundle) this.f886e;
        if (bundle3 != null) {
            bundle3.remove(str);
        }
        Bundle bundle4 = (Bundle) this.f886e;
        if (bundle4 == null || bundle4.isEmpty()) {
            this.f886e = null;
        }
        return bundle2;
    }

    public void d(AttributeSet attributeSet, int i2) {
        int resourceId;
        int resourceId2;
        CompoundButton compoundButton = (CompoundButton) this.f885d;
        Context context = compoundButton.getContext();
        int[] iArr = p004d.a.f1986m;
        C0018j c0018jQ = C0018j.q(context, attributeSet, iArr, i2);
        TypedArray typedArray = (TypedArray) c0018jQ.f460c;
        J.k(compoundButton, compoundButton.getContext(), iArr, attributeSet, (TypedArray) c0018jQ.f460c, i2);
        try {
            if (typedArray.hasValue(1) && (resourceId2 = typedArray.getResourceId(1, 0)) != 0) {
                try {
                    compoundButton.setButtonDrawable(P.e.s(compoundButton.getContext(), resourceId2));
                } catch (Resources.NotFoundException unused) {
                    if (typedArray.hasValue(0)) {
                        compoundButton.setButtonDrawable(P.e.s(compoundButton.getContext(), resourceId));
                    }
                }
            } else if (typedArray.hasValue(0) && (resourceId = typedArray.getResourceId(0, 0)) != 0) {
                compoundButton.setButtonDrawable(P.e.s(compoundButton.getContext(), resourceId));
            }
            if (typedArray.hasValue(2)) {
                compoundButton.setButtonTintList(c0018jQ.g(2));
            }
            if (typedArray.hasValue(3)) {
                compoundButton.setButtonTintMode(AbstractC0137m0.b(typedArray.getInt(3, -1), null));
            }
        } finally {
            c0018jQ.s();
        }
    }

    public void e(String str, d dVar) {
        Object obj;
        p017l.f fVar = (p017l.f) this.f885d;
        p017l.c cVarA = fVar.a(str);
        if (cVarA != null) {
            obj = cVarA.b;
        } else {
            p017l.c cVar = new p017l.c(str, dVar);
            fVar.f2873j++;
            p017l.c cVar2 = fVar.f2871h;
            if (cVar2 == null) {
                fVar.g = cVar;
                fVar.f2871h = cVar;
            } else {
                cVar2.f2867c = cVar;
                cVar.f2868d = cVar2;
                fVar.f2871h = cVar;
            }
            obj = null;
        }
        if (((d) obj) != null) {
            throw new IllegalArgumentException("SavedStateProvider with the given key is already registered");
        }
    }

    public e() {
        this.f885d = new p017l.f();
        this.f884c = true;
    }
}
