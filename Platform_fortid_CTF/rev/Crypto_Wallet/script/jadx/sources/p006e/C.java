package p006e;

import android.R;
import android.content.Context;
import android.util.AttributeSet;
import android.view.View;
import java.lang.reflect.Constructor;
import p013j.C0117c0;
import p013j.C0140o;
import p013j.C0144q;
import p013j.D;
import p013j.r;
import p023o.j;

/* JADX INFO: loaded from: classes.dex */
public class C {
    public static final Class[] b = {Context.class, AttributeSet.class};

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public static final int[] f2082c = {R.attr.onClick};

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public static final int[] f2083d = {R.attr.accessibilityHeading};

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public static final int[] f2084e = {R.attr.accessibilityPaneTitle};
    public static final int[] f = {R.attr.screenReaderFocusable};
    public static final String[] g = {"android.widget.", "android.view.", "android.webkit."};

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public static final j f2085h = new j(0);

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final Object[] f2086a = new Object[2];

    public C0140o a(Context context, AttributeSet attributeSet) {
        return new C0140o(context, attributeSet);
    }

    public C0144q b(Context context, AttributeSet attributeSet) {
        return new C0144q(context, attributeSet, com.fortid.cryptowallet.R.attr.buttonStyle);
    }

    public r c(Context context, AttributeSet attributeSet) {
        return new r(context, attributeSet, com.fortid.cryptowallet.R.attr.checkboxStyle);
    }

    public D d(Context context, AttributeSet attributeSet) {
        return new D(context, attributeSet);
    }

    public C0117c0 e(Context context, AttributeSet attributeSet) {
        return new C0117c0(context, attributeSet);
    }

    public final View f(Context context, String str, String str2) {
        String strConcat;
        j jVar = f2085h;
        Constructor constructor = (Constructor) jVar.get(str);
        if (constructor == null) {
            if (str2 != null) {
                try {
                    strConcat = str2.concat(str);
                } catch (Exception unused) {
                    return null;
                }
            } else {
                strConcat = str;
            }
            constructor = Class.forName(strConcat, false, context.getClassLoader()).asSubclass(View.class).getConstructor(b);
            jVar.put(str, constructor);
        }
        constructor.setAccessible(true);
        return (View) constructor.newInstance(this.f2086a);
    }
}
