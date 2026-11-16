package p006e;

import B.b;
import B.i;
import B.n;
import C.g;
import J.a;
import X.h;
import a0.e;
import android.R;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.content.res.Configuration;
import android.content.res.Resources;
import android.os.Build;
import android.os.Bundle;
import android.util.AttributeSet;
import android.util.Log;
import android.view.ContextThemeWrapper;
import android.view.KeyEvent;
import android.view.MenuInflater;
import android.view.MenuItem;
import android.view.View;
import android.view.ViewGroup;
import androidx.activity.f;
import androidx.activity.k;
import androidx.fragment.app.AbstractComponentCallbacksC0075q;
import androidx.fragment.app.C0076s;
import androidx.fragment.app.G;
import androidx.fragment.app.N;
import androidx.lifecycle.EnumC0088l;
import androidx.lifecycle.EnumC0089m;
import androidx.lifecycle.t;
import java.io.FileDescriptor;
import java.io.PrintWriter;
import java.lang.reflect.InvocationTargetException;
import java.lang.reflect.Method;
import java.util.ArrayList;
import p006e.AbstractActivityC0104h;
import p009h.c;
import p009h.j;
import p013j.C0151u;
import p013j.M0;
import p013j.d1;
import p013j.f1;

/* JADX INFO: renamed from: e.h, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public abstract class AbstractActivityC0104h extends k implements InterfaceC0105i {

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public boolean f2154t;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public boolean f2155u;

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public z f2157w;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public final g f2152r = new g(18, new C0076s(this));

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public final t f2153s = new t(this);

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public boolean f2156v = true;

    public AbstractActivityC0104h() {
        ((e) this.f947e.f888c).e("android:support:lifecycle", new androidx.activity.e(1, this));
        final int i2 = 0;
        g(new a(this) { // from class: androidx.fragment.app.r
            public final /* synthetic */ AbstractActivityC0104h b;

            {
                this.b = this;
            }

            @Override // J.a
            public final void a(Object obj) {
                switch (i2) {
                    case 0:
                        this.b.f2152r.A();
                        break;
                    default:
                        this.b.f2152r.A();
                        break;
                }
            }
        });
        final int i3 = 1;
        this.f953m.add(new a(this) { // from class: androidx.fragment.app.r
            public final /* synthetic */ AbstractActivityC0104h b;

            {
                this.b = this;
            }

            @Override // J.a
            public final void a(Object obj) {
                switch (i3) {
                    case 0:
                        this.b.f2152r.A();
                        break;
                    default:
                        this.b.f2152r.A();
                        break;
                }
            }
        });
        h(new f(this, 1));
    }

    public static boolean n(G g) {
        boolean zN = false;
        for (AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q : g.f1250c.i()) {
            if (abstractComponentCallbacksC0075q != null) {
                C0076s c0076s = abstractComponentCallbacksC0075q.f1418s;
                if ((c0076s == null ? null : c0076s.f1430k) != null) {
                    zN |= n(abstractComponentCallbacksC0075q.g());
                }
                N n2 = abstractComponentCallbacksC0075q.f1398N;
                EnumC0089m enumC0089m = EnumC0089m.f1472j;
                if (n2 != null) {
                    n2.f();
                    if (n2.f1306c.f1478c.compareTo(enumC0089m) >= 0) {
                        abstractComponentCallbacksC0075q.f1398N.f1306c.g();
                        zN = true;
                    }
                }
                if (abstractComponentCallbacksC0075q.f1397M.f1478c.compareTo(enumC0089m) >= 0) {
                    abstractComponentCallbacksC0075q.f1397M.g();
                    zN = true;
                }
            }
        }
        return zN;
    }

    @Override // android.app.Activity
    public final void addContentView(View view, ViewGroup.LayoutParams layoutParams) {
        m();
        z zVar = (z) l();
        zVar.v();
        ((ViewGroup) zVar.f2195A.findViewById(R.id.content)).addView(view, layoutParams);
        zVar.f2229m.a(zVar.f2228l.getCallback());
    }

    /* JADX WARN: Code duplicated, block: B:102:0x0194  */
    /* JADX WARN: Code duplicated, block: B:105:0x01a3  */
    /* JADX WARN: Code duplicated, block: B:108:0x01ae  */
    /* JADX WARN: Code duplicated, block: B:111:0x01b6  */
    /* JADX WARN: Code duplicated, block: B:114:0x01be  */
    /* JADX WARN: Code duplicated, block: B:117:0x01c6  */
    /* JADX WARN: Code duplicated, block: B:118:0x01c9  */
    /* JADX WARN: Code duplicated, block: B:122:0x01df  */
    /* JADX WARN: Code duplicated, block: B:124:0x01e9  */
    /* JADX WARN: Code duplicated, block: B:125:0x01ed  */
    /* JADX WARN: Code duplicated, block: B:136:0x020e A[Catch: all -> 0x0202, TRY_LEAVE, TryCatch #0 {, blocks: (B:127:0x01f0, B:129:0x01f4, B:135:0x020c, B:136:0x020e, B:138:0x0212, B:144:0x0222, B:143:0x0219, B:134:0x0205), top: B:154:0x01f0, inners: #6 }] */
    /* JADX WARN: Code duplicated, block: B:154:0x01f0 A[EXC_TOP_SPLITTER, SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:162:0x01f4 A[EXC_TOP_SPLITTER, SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:165:0x0212 A[EXC_TOP_SPLITTER, SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:44:0x0099  */
    /* JADX WARN: Code duplicated, block: B:47:0x00a5  */
    /* JADX WARN: Code duplicated, block: B:50:0x00ab  */
    /* JADX WARN: Code duplicated, block: B:52:0x00d4  */
    /* JADX WARN: Code duplicated, block: B:55:0x00e3  */
    /* JADX WARN: Code duplicated, block: B:57:0x00eb  */
    /* JADX WARN: Code duplicated, block: B:60:0x00f3  */
    /* JADX WARN: Code duplicated, block: B:63:0x00fb  */
    /* JADX WARN: Code duplicated, block: B:66:0x0106  */
    /* JADX WARN: Code duplicated, block: B:69:0x010e  */
    /* JADX WARN: Code duplicated, block: B:72:0x0116  */
    /* JADX WARN: Code duplicated, block: B:75:0x011e  */
    /* JADX WARN: Code duplicated, block: B:78:0x0126  */
    /* JADX WARN: Code duplicated, block: B:81:0x012e  */
    /* JADX WARN: Code duplicated, block: B:84:0x013a  */
    /* JADX WARN: Code duplicated, block: B:87:0x0149  */
    /* JADX WARN: Code duplicated, block: B:90:0x0158  */
    /* JADX WARN: Code duplicated, block: B:93:0x0167  */
    /* JADX WARN: Code duplicated, block: B:96:0x0176  */
    /* JADX WARN: Code duplicated, block: B:99:0x0185  */
    @Override // android.app.Activity, android.view.ContextThemeWrapper, android.content.ContextWrapper
    public final void attachBaseContext(Context context) {
        Configuration configuration;
        Configuration configuration2;
        Configuration configuration3;
        c cVar;
        Resources.Theme theme;
        Method method;
        float f;
        float f2;
        int i2;
        int i3;
        int i4;
        int i5;
        int i6;
        int i7;
        int i8;
        int i9;
        int i10;
        int i11;
        int i12;
        int i13;
        int i14;
        int i15;
        int i16;
        int i17;
        int i18;
        int i19;
        int i20;
        int i21;
        int i22;
        int i23;
        int i24;
        int i25;
        int i26;
        int i27;
        int i28;
        int i29;
        int i30;
        int i31;
        int i32;
        int i33;
        int i34;
        int i35;
        int i36;
        int i37;
        int i38;
        int i39;
        int i40;
        int i41;
        z zVar = (z) l();
        zVar.f2208O = true;
        int i42 = zVar.f2212S;
        if (i42 == -100) {
            i42 = n.b;
        }
        int iB = zVar.B(context, i42);
        if (n.b(context) && n.b(context)) {
            if (Build.VERSION.SDK_INT < 33) {
                synchronized (n.f2166i) {
                    try {
                        G.f fVar = n.f2162c;
                        if (fVar == null) {
                            if (n.f2163d == null) {
                                n.f2163d = G.f.a(p043z.c.e(context));
                            }
                            if (!n.f2163d.f173a.f174a.isEmpty()) {
                                n.f2162c = n.f2163d;
                            }
                        } else if (!fVar.equals(n.f2163d)) {
                            G.f fVar2 = n.f2162c;
                            n.f2163d = fVar2;
                            p043z.c.d(context, fVar2.f173a.f174a.toLanguageTags());
                        }
                    } catch (Throwable th) {
                        throw th;
                    }
                }
            } else if (!n.f) {
                n.f2161a.execute(new h(context, 2));
            }
        }
        G.f fVarN = z.n(context);
        if (context instanceof ContextThemeWrapper) {
            try {
                ((ContextThemeWrapper) context).applyOverrideConfiguration(z.s(context, iB, fVarN, null, false));
            } catch (IllegalStateException unused) {
                if (context instanceof c) {
                    try {
                        ((c) context).a(z.s(context, iB, fVarN, null, false));
                    } catch (IllegalStateException unused2) {
                        if (z.f2194j0) {
                            Configuration configuration4 = new Configuration();
                            configuration4.uiMode = -1;
                            configuration4.fontScale = 0.0f;
                            configuration = context.createConfigurationContext(configuration4).getResources().getConfiguration();
                            configuration2 = context.getResources().getConfiguration();
                            configuration.uiMode = configuration2.uiMode;
                            if (configuration.equals(configuration2)) {
                                configuration3 = null;
                            } else {
                                configuration3 = new Configuration();
                                configuration3.fontScale = 0.0f;
                                if (configuration.diff(configuration2) != 0) {
                                    f = configuration.fontScale;
                                    f2 = configuration2.fontScale;
                                    if (f != f2) {
                                        configuration3.fontScale = f2;
                                    }
                                    i2 = configuration.mcc;
                                    i3 = configuration2.mcc;
                                    if (i2 != i3) {
                                        configuration3.mcc = i3;
                                    }
                                    i4 = configuration.mnc;
                                    i5 = configuration2.mnc;
                                    if (i4 != i5) {
                                        configuration3.mnc = i5;
                                    }
                                    s.a(configuration, configuration2, configuration3);
                                    i6 = configuration.touchscreen;
                                    i7 = configuration2.touchscreen;
                                    if (i6 != i7) {
                                        configuration3.touchscreen = i7;
                                    }
                                    i8 = configuration.keyboard;
                                    i9 = configuration2.keyboard;
                                    if (i8 != i9) {
                                        configuration3.keyboard = i9;
                                    }
                                    i10 = configuration.keyboardHidden;
                                    i11 = configuration2.keyboardHidden;
                                    if (i10 != i11) {
                                        configuration3.keyboardHidden = i11;
                                    }
                                    i12 = configuration.navigation;
                                    i13 = configuration2.navigation;
                                    if (i12 != i13) {
                                        configuration3.navigation = i13;
                                    }
                                    i14 = configuration.navigationHidden;
                                    i15 = configuration2.navigationHidden;
                                    if (i14 != i15) {
                                        configuration3.navigationHidden = i15;
                                    }
                                    i16 = configuration.orientation;
                                    i17 = configuration2.orientation;
                                    if (i16 != i17) {
                                        configuration3.orientation = i17;
                                    }
                                    i18 = configuration.screenLayout & 15;
                                    i19 = configuration2.screenLayout & 15;
                                    if (i18 != i19) {
                                        configuration3.screenLayout |= i19;
                                    }
                                    i20 = configuration.screenLayout & 192;
                                    i21 = configuration2.screenLayout & 192;
                                    if (i20 != i21) {
                                        configuration3.screenLayout |= i21;
                                    }
                                    i22 = configuration.screenLayout & 48;
                                    i23 = configuration2.screenLayout & 48;
                                    if (i22 != i23) {
                                        configuration3.screenLayout |= i23;
                                    }
                                    i24 = configuration.screenLayout & 768;
                                    i25 = configuration2.screenLayout & 768;
                                    if (i24 != i25) {
                                        configuration3.screenLayout |= i25;
                                    }
                                    i26 = configuration.colorMode & 3;
                                    i27 = configuration2.colorMode & 3;
                                    if (i26 != i27) {
                                        configuration3.colorMode |= i27;
                                    }
                                    i28 = configuration.colorMode & 12;
                                    i29 = configuration2.colorMode & 12;
                                    if (i28 != i29) {
                                        configuration3.colorMode |= i29;
                                    }
                                    i30 = configuration.uiMode & 15;
                                    i31 = configuration2.uiMode & 15;
                                    if (i30 != i31) {
                                        configuration3.uiMode |= i31;
                                    }
                                    i32 = configuration.uiMode & 48;
                                    i33 = configuration2.uiMode & 48;
                                    if (i32 != i33) {
                                        configuration3.uiMode |= i33;
                                    }
                                    i34 = configuration.screenWidthDp;
                                    i35 = configuration2.screenWidthDp;
                                    if (i34 != i35) {
                                        configuration3.screenWidthDp = i35;
                                    }
                                    i36 = configuration.screenHeightDp;
                                    i37 = configuration2.screenHeightDp;
                                    if (i36 != i37) {
                                        configuration3.screenHeightDp = i37;
                                    }
                                    i38 = configuration.smallestScreenWidthDp;
                                    i39 = configuration2.smallestScreenWidthDp;
                                    if (i38 != i39) {
                                        configuration3.smallestScreenWidthDp = i39;
                                    }
                                    i40 = configuration.densityDpi;
                                    i41 = configuration2.densityDpi;
                                    if (i40 != i41) {
                                        configuration3.densityDpi = i41;
                                    }
                                }
                            }
                            Configuration configurationS = z.s(context, iB, fVarN, configuration3, true);
                            cVar = new c(context, com.fortid.cryptowallet.R.style.Theme_AppCompat_Empty);
                            cVar.a(configurationS);
                            try {
                                if (context.getTheme() != null) {
                                    theme = cVar.getTheme();
                                    if (Build.VERSION.SDK_INT >= 29) {
                                        n.a(theme);
                                    } else {
                                        synchronized (b.f10e) {
                                            if (b.g) {
                                                method = b.f;
                                                if (method != null) {
                                                    method.invoke(theme, null);
                                                }
                                            } else {
                                                try {
                                                    Method declaredMethod = Resources.Theme.class.getDeclaredMethod("rebase", null);
                                                    b.f = declaredMethod;
                                                    declaredMethod.setAccessible(true);
                                                } catch (NoSuchMethodException e2) {
                                                    Log.i("ResourcesCompat", "Failed to retrieve rebase() method", e2);
                                                }
                                                b.g = true;
                                                method = b.f;
                                                if (method != null) {
                                                    try {
                                                        method.invoke(theme, null);
                                                    } catch (IllegalAccessException | InvocationTargetException e3) {
                                                        Log.i("ResourcesCompat", "Failed to invoke rebase() method via reflection", e3);
                                                        b.f = null;
                                                    }
                                                }
                                            }
                                        }
                                    }
                                }
                            } catch (NullPointerException unused3) {
                            }
                            context = cVar;
                        }
                    }
                } else if (z.f2194j0) {
                    Configuration configuration5 = new Configuration();
                    configuration5.uiMode = -1;
                    configuration5.fontScale = 0.0f;
                    configuration = context.createConfigurationContext(configuration5).getResources().getConfiguration();
                    configuration2 = context.getResources().getConfiguration();
                    configuration.uiMode = configuration2.uiMode;
                    if (configuration.equals(configuration2)) {
                        configuration3 = new Configuration();
                        configuration3.fontScale = 0.0f;
                        if (configuration.diff(configuration2) != 0) {
                            f = configuration.fontScale;
                            f2 = configuration2.fontScale;
                            if (f != f2) {
                                configuration3.fontScale = f2;
                            }
                            i2 = configuration.mcc;
                            i3 = configuration2.mcc;
                            if (i2 != i3) {
                                configuration3.mcc = i3;
                            }
                            i4 = configuration.mnc;
                            i5 = configuration2.mnc;
                            if (i4 != i5) {
                                configuration3.mnc = i5;
                            }
                            s.a(configuration, configuration2, configuration3);
                            i6 = configuration.touchscreen;
                            i7 = configuration2.touchscreen;
                            if (i6 != i7) {
                                configuration3.touchscreen = i7;
                            }
                            i8 = configuration.keyboard;
                            i9 = configuration2.keyboard;
                            if (i8 != i9) {
                                configuration3.keyboard = i9;
                            }
                            i10 = configuration.keyboardHidden;
                            i11 = configuration2.keyboardHidden;
                            if (i10 != i11) {
                                configuration3.keyboardHidden = i11;
                            }
                            i12 = configuration.navigation;
                            i13 = configuration2.navigation;
                            if (i12 != i13) {
                                configuration3.navigation = i13;
                            }
                            i14 = configuration.navigationHidden;
                            i15 = configuration2.navigationHidden;
                            if (i14 != i15) {
                                configuration3.navigationHidden = i15;
                            }
                            i16 = configuration.orientation;
                            i17 = configuration2.orientation;
                            if (i16 != i17) {
                                configuration3.orientation = i17;
                            }
                            i18 = configuration.screenLayout & 15;
                            i19 = configuration2.screenLayout & 15;
                            if (i18 != i19) {
                                configuration3.screenLayout |= i19;
                            }
                            i20 = configuration.screenLayout & 192;
                            i21 = configuration2.screenLayout & 192;
                            if (i20 != i21) {
                                configuration3.screenLayout |= i21;
                            }
                            i22 = configuration.screenLayout & 48;
                            i23 = configuration2.screenLayout & 48;
                            if (i22 != i23) {
                                configuration3.screenLayout |= i23;
                            }
                            i24 = configuration.screenLayout & 768;
                            i25 = configuration2.screenLayout & 768;
                            if (i24 != i25) {
                                configuration3.screenLayout |= i25;
                            }
                            i26 = configuration.colorMode & 3;
                            i27 = configuration2.colorMode & 3;
                            if (i26 != i27) {
                                configuration3.colorMode |= i27;
                            }
                            i28 = configuration.colorMode & 12;
                            i29 = configuration2.colorMode & 12;
                            if (i28 != i29) {
                                configuration3.colorMode |= i29;
                            }
                            i30 = configuration.uiMode & 15;
                            i31 = configuration2.uiMode & 15;
                            if (i30 != i31) {
                                configuration3.uiMode |= i31;
                            }
                            i32 = configuration.uiMode & 48;
                            i33 = configuration2.uiMode & 48;
                            if (i32 != i33) {
                                configuration3.uiMode |= i33;
                            }
                            i34 = configuration.screenWidthDp;
                            i35 = configuration2.screenWidthDp;
                            if (i34 != i35) {
                                configuration3.screenWidthDp = i35;
                            }
                            i36 = configuration.screenHeightDp;
                            i37 = configuration2.screenHeightDp;
                            if (i36 != i37) {
                                configuration3.screenHeightDp = i37;
                            }
                            i38 = configuration.smallestScreenWidthDp;
                            i39 = configuration2.smallestScreenWidthDp;
                            if (i38 != i39) {
                                configuration3.smallestScreenWidthDp = i39;
                            }
                            i40 = configuration.densityDpi;
                            i41 = configuration2.densityDpi;
                            if (i40 != i41) {
                                configuration3.densityDpi = i41;
                            }
                        }
                    } else {
                        configuration3 = null;
                    }
                    Configuration configurationS2 = z.s(context, iB, fVarN, configuration3, true);
                    cVar = new c(context, com.fortid.cryptowallet.R.style.Theme_AppCompat_Empty);
                    cVar.a(configurationS2);
                    if (context.getTheme() != null) {
                        theme = cVar.getTheme();
                        if (Build.VERSION.SDK_INT >= 29) {
                            n.a(theme);
                        } else {
                            synchronized (b.f10e) {
                                if (b.g) {
                                    Method declaredMethod2 = Resources.Theme.class.getDeclaredMethod("rebase", null);
                                    b.f = declaredMethod2;
                                    declaredMethod2.setAccessible(true);
                                    b.g = true;
                                    method = b.f;
                                    if (method != null) {
                                        method.invoke(theme, null);
                                    }
                                } else {
                                    method = b.f;
                                    if (method != null) {
                                        method.invoke(theme, null);
                                    }
                                }
                            }
                        }
                    }
                    context = cVar;
                }
            }
        } else if (context instanceof c) {
            ((c) context).a(z.s(context, iB, fVarN, null, false));
        } else if (z.f2194j0) {
            Configuration configuration6 = new Configuration();
            configuration6.uiMode = -1;
            configuration6.fontScale = 0.0f;
            configuration = context.createConfigurationContext(configuration6).getResources().getConfiguration();
            configuration2 = context.getResources().getConfiguration();
            configuration.uiMode = configuration2.uiMode;
            if (configuration.equals(configuration2)) {
                configuration3 = new Configuration();
                configuration3.fontScale = 0.0f;
                if (configuration.diff(configuration2) != 0) {
                    f = configuration.fontScale;
                    f2 = configuration2.fontScale;
                    if (f != f2) {
                        configuration3.fontScale = f2;
                    }
                    i2 = configuration.mcc;
                    i3 = configuration2.mcc;
                    if (i2 != i3) {
                        configuration3.mcc = i3;
                    }
                    i4 = configuration.mnc;
                    i5 = configuration2.mnc;
                    if (i4 != i5) {
                        configuration3.mnc = i5;
                    }
                    s.a(configuration, configuration2, configuration3);
                    i6 = configuration.touchscreen;
                    i7 = configuration2.touchscreen;
                    if (i6 != i7) {
                        configuration3.touchscreen = i7;
                    }
                    i8 = configuration.keyboard;
                    i9 = configuration2.keyboard;
                    if (i8 != i9) {
                        configuration3.keyboard = i9;
                    }
                    i10 = configuration.keyboardHidden;
                    i11 = configuration2.keyboardHidden;
                    if (i10 != i11) {
                        configuration3.keyboardHidden = i11;
                    }
                    i12 = configuration.navigation;
                    i13 = configuration2.navigation;
                    if (i12 != i13) {
                        configuration3.navigation = i13;
                    }
                    i14 = configuration.navigationHidden;
                    i15 = configuration2.navigationHidden;
                    if (i14 != i15) {
                        configuration3.navigationHidden = i15;
                    }
                    i16 = configuration.orientation;
                    i17 = configuration2.orientation;
                    if (i16 != i17) {
                        configuration3.orientation = i17;
                    }
                    i18 = configuration.screenLayout & 15;
                    i19 = configuration2.screenLayout & 15;
                    if (i18 != i19) {
                        configuration3.screenLayout |= i19;
                    }
                    i20 = configuration.screenLayout & 192;
                    i21 = configuration2.screenLayout & 192;
                    if (i20 != i21) {
                        configuration3.screenLayout |= i21;
                    }
                    i22 = configuration.screenLayout & 48;
                    i23 = configuration2.screenLayout & 48;
                    if (i22 != i23) {
                        configuration3.screenLayout |= i23;
                    }
                    i24 = configuration.screenLayout & 768;
                    i25 = configuration2.screenLayout & 768;
                    if (i24 != i25) {
                        configuration3.screenLayout |= i25;
                    }
                    i26 = configuration.colorMode & 3;
                    i27 = configuration2.colorMode & 3;
                    if (i26 != i27) {
                        configuration3.colorMode |= i27;
                    }
                    i28 = configuration.colorMode & 12;
                    i29 = configuration2.colorMode & 12;
                    if (i28 != i29) {
                        configuration3.colorMode |= i29;
                    }
                    i30 = configuration.uiMode & 15;
                    i31 = configuration2.uiMode & 15;
                    if (i30 != i31) {
                        configuration3.uiMode |= i31;
                    }
                    i32 = configuration.uiMode & 48;
                    i33 = configuration2.uiMode & 48;
                    if (i32 != i33) {
                        configuration3.uiMode |= i33;
                    }
                    i34 = configuration.screenWidthDp;
                    i35 = configuration2.screenWidthDp;
                    if (i34 != i35) {
                        configuration3.screenWidthDp = i35;
                    }
                    i36 = configuration.screenHeightDp;
                    i37 = configuration2.screenHeightDp;
                    if (i36 != i37) {
                        configuration3.screenHeightDp = i37;
                    }
                    i38 = configuration.smallestScreenWidthDp;
                    i39 = configuration2.smallestScreenWidthDp;
                    if (i38 != i39) {
                        configuration3.smallestScreenWidthDp = i39;
                    }
                    i40 = configuration.densityDpi;
                    i41 = configuration2.densityDpi;
                    if (i40 != i41) {
                        configuration3.densityDpi = i41;
                    }
                }
            } else {
                configuration3 = null;
            }
            Configuration configurationS3 = z.s(context, iB, fVarN, configuration3, true);
            cVar = new c(context, com.fortid.cryptowallet.R.style.Theme_AppCompat_Empty);
            cVar.a(configurationS3);
            if (context.getTheme() != null) {
                theme = cVar.getTheme();
                if (Build.VERSION.SDK_INT >= 29) {
                    n.a(theme);
                } else {
                    synchronized (b.f10e) {
                        if (b.g) {
                            Method declaredMethod3 = Resources.Theme.class.getDeclaredMethod("rebase", null);
                            b.f = declaredMethod3;
                            declaredMethod3.setAccessible(true);
                            b.g = true;
                            method = b.f;
                            if (method != null) {
                                method.invoke(theme, null);
                            }
                        } else {
                            method = b.f;
                            if (method != null) {
                                method.invoke(theme, null);
                            }
                        }
                    }
                }
            }
            context = cVar;
        }
        super.attachBaseContext(context);
    }

    @Override // android.app.Activity
    public final void closeOptionsMenu() {
        ((z) l()).z();
        if (getWindow().hasFeature(0)) {
            super.closeOptionsMenu();
        }
    }

    @Override // androidx.activity.k, android.app.Activity, android.view.Window.Callback
    public final boolean dispatchKeyEvent(KeyEvent keyEvent) {
        keyEvent.getKeyCode();
        ((z) l()).z();
        return super.dispatchKeyEvent(keyEvent);
    }

    /* JADX WARN: Can't fix incorrect switch cases order, some code will duplicate */
    /* JADX WARN: Code duplicated, block: B:25:0x003f  */
    /* JADX WARN: Failed to restore switch over string. Please report as a decompilation issue */
    @Override // android.app.Activity
    public final void dump(String str, FileDescriptor fileDescriptor, PrintWriter printWriter, String[] strArr) {
        super.dump(str, fileDescriptor, printWriter, strArr);
        if (strArr != null && strArr.length != 0) {
            String str2 = strArr[0];
            switch (str2.hashCode()) {
                case -645125871:
                    if (str2.equals("--translation") && Build.VERSION.SDK_INT >= 31) {
                    }
                    break;
                case 100470631:
                    if (str2.equals("--dump-dumpable")) {
                        if (Build.VERSION.SDK_INT >= 33) {
                        }
                    }
                    break;
                case 472614934:
                    if (str2.equals("--list-dumpables")) {
                        if (Build.VERSION.SDK_INT >= 33) {
                        }
                    }
                    break;
                case 1159329357:
                    if (str2.equals("--contentcapture") && Build.VERSION.SDK_INT >= 29) {
                    }
                    break;
                case 1455016274:
                    if (str2.equals("--autofill")) {
                    }
                    break;
            }
            return;
        }
        printWriter.print(str);
        printWriter.print("Local FragmentActivity ");
        printWriter.print(Integer.toHexString(System.identityHashCode(this)));
        printWriter.println(" State:");
        String str3 = str + "  ";
        printWriter.print(str3);
        printWriter.print("mCreated=");
        printWriter.print(this.f2154t);
        printWriter.print(" mResumed=");
        printWriter.print(this.f2155u);
        printWriter.print(" mStopped=");
        printWriter.print(this.f2156v);
        if (getApplication() != null) {
            i.y(this).v(str3, printWriter);
        }
        ((C0076s) this.f2152r.b).f1429j.u(str, fileDescriptor, printWriter, strArr);
    }

    @Override // android.app.Activity
    public final View findViewById(int i2) {
        z zVar = (z) l();
        zVar.v();
        return zVar.f2228l.findViewById(i2);
    }

    @Override // android.app.Activity
    public final MenuInflater getMenuInflater() {
        z zVar = (z) l();
        if (zVar.f2232p == null) {
            zVar.z();
            J j2 = zVar.f2231o;
            zVar.f2232p = new p009h.h(j2 != null ? j2.a0() : zVar.f2227k);
        }
        return zVar.f2232p;
    }

    @Override // android.view.ContextThemeWrapper, android.content.ContextWrapper, android.content.Context
    public final Resources getResources() {
        int i2 = f1.f2715a;
        return super.getResources();
    }

    @Override // android.app.Activity
    public final void invalidateOptionsMenu() {
        z zVar = (z) l();
        if (zVar.f2231o != null) {
            zVar.z();
            zVar.f2231o.getClass();
            zVar.A(0);
        }
    }

    public final n l() {
        if (this.f2157w == null) {
            l lVar = n.f2161a;
            this.f2157w = new z(this, null, this, this);
        }
        return this.f2157w;
    }

    public final void m() {
        androidx.lifecycle.G.b(getWindow().getDecorView(), this);
        View decorView = getWindow().getDecorView();
        T0.c.e(decorView, "<this>");
        decorView.setTag(com.fortid.cryptowallet.R.id.view_tree_view_model_store_owner, this);
        P.e.Q(getWindow().getDecorView(), this);
        P.e.R(getWindow().getDecorView(), this);
    }

    public final void o() {
        super.onDestroy();
        ((C0076s) this.f2152r.b).f1429j.k();
        this.f2153s.d(EnumC0088l.ON_DESTROY);
    }

    @Override // androidx.activity.k, android.app.Activity
    public final void onActivityResult(int i2, int i3, Intent intent) {
        this.f2152r.A();
        super.onActivityResult(i2, i3, intent);
    }

    @Override // androidx.activity.k, android.app.Activity, android.content.ComponentCallbacks
    public final void onConfigurationChanged(Configuration configuration) {
        super.onConfigurationChanged(configuration);
        z zVar = (z) l();
        if (zVar.F && zVar.f2242z) {
            zVar.z();
            J j2 = zVar.f2231o;
            if (j2 != null) {
                j2.d0(j2.g.getResources().getBoolean(com.fortid.cryptowallet.R.bool.abc_action_bar_embed_tabs));
            }
        }
        C0151u c0151uA = C0151u.a();
        Context context = zVar.f2227k;
        synchronized (c0151uA) {
            M0 m1 = c0151uA.f2794a;
            synchronized (m1) {
                p023o.h hVar = (p023o.h) m1.b.get(context);
                if (hVar != null) {
                    hVar.a();
                }
            }
        }
        zVar.f2211R = new Configuration(zVar.f2227k.getResources().getConfiguration());
        zVar.l(false, false);
    }

    @Override // android.app.Activity, android.view.Window.Callback
    public final void onContentChanged() {
    }

    @Override // androidx.activity.k, android.app.Activity
    public void onCreate(Bundle bundle) {
        super.onCreate(bundle);
        this.f2153s.d(EnumC0088l.ON_CREATE);
        G g = ((C0076s) this.f2152r.b).f1429j;
        g.f1241E = false;
        g.F = false;
        g.f1247L.f1282h = false;
        g.t(1);
    }

    @Override // android.app.Activity, android.view.LayoutInflater.Factory2
    public final View onCreateView(View view, String str, Context context, AttributeSet attributeSet) {
        View viewOnCreateView = ((C0076s) this.f2152r.b).f1429j.f.onCreateView(view, str, context, attributeSet);
        return viewOnCreateView == null ? super.onCreateView(view, str, context, attributeSet) : viewOnCreateView;
    }

    @Override // android.app.Activity
    public void onDestroy() {
        o();
        l().d();
    }

    @Override // androidx.activity.k, android.app.Activity, android.view.Window.Callback
    public final boolean onMenuItemSelected(int i2, MenuItem menuItem) {
        Intent intentA;
        if (p(i2, menuItem)) {
            return true;
        }
        z zVar = (z) l();
        zVar.z();
        J j2 = zVar.f2231o;
        if (menuItem.getItemId() == 16908332 && j2 != null && (((d1) j2.f2104k).b & 4) != 0 && (intentA = p043z.c.a(this)) != null) {
            if (!shouldUpRecreateTask(intentA)) {
                navigateUpTo(intentA);
                return true;
            }
            ArrayList arrayList = new ArrayList();
            Intent intentA2 = p043z.c.a(this);
            if (intentA2 == null) {
                intentA2 = p043z.c.a(this);
            }
            if (intentA2 != null) {
                ComponentName component = intentA2.getComponent();
                if (component == null) {
                    component = intentA2.resolveActivity(getPackageManager());
                }
                int size = arrayList.size();
                try {
                    Intent intentB = p043z.c.b(this, component);
                    while (intentB != null) {
                        arrayList.add(size, intentB);
                        intentB = p043z.c.b(this, intentB.getComponent());
                    }
                    arrayList.add(intentA2);
                } catch (PackageManager.NameNotFoundException e2) {
                    Log.e("TaskStackBuilder", "Bad ComponentName while traversing activity parent metadata");
                    throw new IllegalArgumentException(e2);
                }
            }
            if (arrayList.isEmpty()) {
                throw new IllegalStateException("No intents added to TaskStackBuilder; cannot startActivities");
            }
            Intent[] intentArr = (Intent[]) arrayList.toArray(new Intent[0]);
            intentArr[0] = new Intent(intentArr[0]).addFlags(268484608);
            startActivities(intentArr, null);
            try {
                finishAffinity();
                return true;
            } catch (IllegalStateException unused) {
                finish();
                return true;
            }
        }
        return false;
    }

    @Override // android.app.Activity
    public final void onPause() {
        super.onPause();
        this.f2155u = false;
        ((C0076s) this.f2152r.b).f1429j.t(5);
        this.f2153s.d(EnumC0088l.ON_PAUSE);
    }

    @Override // android.app.Activity
    public final void onPostCreate(Bundle bundle) {
        super.onPostCreate(bundle);
        ((z) l()).v();
    }

    @Override // android.app.Activity
    public final void onPostResume() {
        q();
        z zVar = (z) l();
        zVar.z();
        J j2 = zVar.f2231o;
        if (j2 != null) {
            j2.f2119z = true;
        }
    }

    @Override // androidx.activity.k, android.app.Activity
    public final void onRequestPermissionsResult(int i2, String[] strArr, int[] iArr) {
        this.f2152r.A();
        super.onRequestPermissionsResult(i2, strArr, iArr);
    }

    @Override // android.app.Activity
    public final void onResume() {
        g gVar = this.f2152r;
        gVar.A();
        super.onResume();
        this.f2155u = true;
        ((C0076s) gVar.b).f1429j.x(true);
    }

    @Override // android.app.Activity
    public final void onStart() {
        r();
        ((z) l()).l(true, false);
    }

    @Override // android.app.Activity
    public final void onStateNotSaved() {
        this.f2152r.A();
    }

    @Override // android.app.Activity
    public final void onStop() {
        s();
        z zVar = (z) l();
        zVar.z();
        J j2 = zVar.f2231o;
        if (j2 != null) {
            j2.f2119z = false;
            j jVar = j2.f2118y;
            if (jVar != null) {
                jVar.a();
            }
        }
    }

    @Override // android.app.Activity
    public final void onTitleChanged(CharSequence charSequence, int i2) {
        super.onTitleChanged(charSequence, i2);
        l().k(charSequence);
    }

    @Override // android.app.Activity
    public final void openOptionsMenu() {
        ((z) l()).z();
        if (getWindow().hasFeature(0)) {
            super.openOptionsMenu();
        }
    }

    public final boolean p(int i2, MenuItem menuItem) {
        if (super.onMenuItemSelected(i2, menuItem)) {
            return true;
        }
        if (i2 == 6) {
            return ((C0076s) this.f2152r.b).f1429j.i();
        }
        return false;
    }

    public final void q() {
        super.onPostResume();
        this.f2153s.d(EnumC0088l.ON_RESUME);
        G g = ((C0076s) this.f2152r.b).f1429j;
        g.f1241E = false;
        g.F = false;
        g.f1247L.f1282h = false;
        g.t(7);
    }

    public final void r() {
        g gVar = this.f2152r;
        gVar.A();
        super.onStart();
        this.f2156v = false;
        boolean z2 = this.f2154t;
        C0076s c0076s = (C0076s) gVar.b;
        if (!z2) {
            this.f2154t = true;
            G g = c0076s.f1429j;
            g.f1241E = false;
            g.F = false;
            g.f1247L.f1282h = false;
            g.t(4);
        }
        c0076s.f1429j.x(true);
        this.f2153s.d(EnumC0088l.ON_START);
        G g2 = c0076s.f1429j;
        g2.f1241E = false;
        g2.F = false;
        g2.f1247L.f1282h = false;
        g2.t(5);
    }

    public final void s() {
        g gVar;
        super.onStop();
        this.f2156v = true;
        do {
            gVar = this.f2152r;
        } while (n(((C0076s) gVar.b).f1429j));
        G g = ((C0076s) gVar.b).f1429j;
        g.F = true;
        g.f1247L.f1282h = true;
        g.t(4);
        this.f2153s.d(EnumC0088l.ON_STOP);
    }

    @Override // android.app.Activity
    public final void setContentView(int i2) {
        m();
        l().h(i2);
    }

    @Override // android.app.Activity, android.view.ContextThemeWrapper, android.content.ContextWrapper, android.content.Context
    public final void setTheme(int i2) {
        super.setTheme(i2);
        ((z) l()).f2213T = i2;
    }

    @Override // androidx.activity.k, android.app.Activity
    public void setContentView(View view) {
        m();
        l().i(view);
    }

    @Override // android.app.Activity, android.view.LayoutInflater.Factory
    public final View onCreateView(String str, Context context, AttributeSet attributeSet) {
        View viewOnCreateView = ((C0076s) this.f2152r.b).f1429j.f.onCreateView(null, str, context, attributeSet);
        return viewOnCreateView == null ? super.onCreateView(str, context, attributeSet) : viewOnCreateView;
    }

    @Override // android.app.Activity
    public final void setContentView(View view, ViewGroup.LayoutParams layoutParams) {
        m();
        l().j(view, layoutParams);
    }
}
