package com.fortid.cryptowallet;

import H0.g;
import H0.k;
import H0.m;
import H0.n;
import I0.ViewOnClickListenerC0000a;
import I0.l;
import K.B;
import K.J;
import M0.b;
import M0.j;
import M0.o;
import M0.p;
import M0.q;
import M0.r;
import T0.c;
import a0.e;
import android.content.Context;
import android.content.res.ColorStateList;
import android.content.res.TypedArray;
import android.graphics.Rect;
import android.os.Build;
import android.os.Bundle;
import android.os.Handler;
import android.util.Base64;
import android.view.KeyEvent;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.view.inputmethod.InputMethodManager;
import android.widget.FrameLayout;
import android.widget.GridLayout;
import android.widget.LinearLayout;
import android.widget.TextView;
import androidx.coordinatorlayout.widget.CoordinatorLayout;
import androidx.core.widget.NestedScrollView;
import c1.d;
import com.fortid.cryptowallet.MainActivity;
import com.google.android.material.button.MaterialButton;
import com.google.android.material.card.MaterialCardView;
import com.google.android.material.snackbar.SnackbarContentLayout;
import com.google.android.material.textfield.TextInputEditText;
import com.google.android.material.textfield.TextInputLayout;
import f1.v;
import java.io.BufferedReader;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.math.BigInteger;
import java.nio.ByteBuffer;
import java.nio.charset.Charset;
import java.nio.charset.StandardCharsets;
import java.security.InvalidAlgorithmParameterException;
import java.security.InvalidKeyException;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.text.Normalizer;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Iterator;
import java.util.LinkedHashMap;
import java.util.WeakHashMap;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.regex.Pattern;
import javax.crypto.BadPaddingException;
import javax.crypto.Cipher;
import javax.crypto.IllegalBlockSizeException;
import javax.crypto.Mac;
import javax.crypto.NoSuchPaddingException;
import javax.crypto.SecretKeyFactory;
import javax.crypto.spec.GCMParameterSpec;
import javax.crypto.spec.PBEKeySpec;
import javax.crypto.spec.SecretKeySpec;
import p006e.AbstractActivityC0104h;
import p006e.C0103g;
import p012i0.a;

/* JADX INFO: loaded from: classes.dex */
public final class MainActivity extends AbstractActivityC0104h {

    /* JADX INFO: renamed from: C, reason: collision with root package name */
    public static final /* synthetic */ int f1624C = 0;

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public int f1625A;

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public int f1626B;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public a f1627x;

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public final ArrayList f1628y;

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public final ExecutorService f1629z;

    public MainActivity() {
        ((e) this.f947e.f888c).e("androidx:appcompat", new a0.a(this));
        h(new C0103g(this));
        this.f1628y = new ArrayList();
        this.f1629z = Executors.newSingleThreadExecutor();
    }

    @Override // p006e.AbstractActivityC0104h, androidx.activity.k, android.app.Activity
    public final void onCreate(Bundle bundle) {
        super.onCreate(bundle);
        View viewInflate = getLayoutInflater().inflate(R.layout.activity_main, (ViewGroup) null, false);
        int i2 = R.id.accountAddress;
        TextView textView = (TextView) P.e.q(viewInflate, R.id.accountAddress);
        if (textView != null) {
            i2 = R.id.accountCard;
            if (((MaterialCardView) P.e.q(viewInflate, R.id.accountCard)) != null) {
                i2 = R.id.accountSubtitle;
                TextView textView2 = (TextView) P.e.q(viewInflate, R.id.accountSubtitle);
                if (textView2 != null) {
                    i2 = R.id.dashboardAddress;
                    TextView textView3 = (TextView) P.e.q(viewInflate, R.id.dashboardAddress);
                    if (textView3 != null) {
                        i2 = R.id.dashboardSection;
                        LinearLayout linearLayout = (LinearLayout) P.e.q(viewInflate, R.id.dashboardSection);
                        if (linearLayout != null) {
                            i2 = R.id.ethTrendChart;
                            if (((TrendChartView) P.e.q(viewInflate, R.id.ethTrendChart)) != null) {
                                i2 = R.id.flagValue;
                                TextView textView4 = (TextView) P.e.q(viewInflate, R.id.flagValue);
                                if (textView4 != null) {
                                    i2 = R.id.mockBalance;
                                    if (((TextView) P.e.q(viewInflate, R.id.mockBalance)) != null) {
                                        i2 = R.id.networkBadge;
                                        if (((TextView) P.e.q(viewInflate, R.id.networkBadge)) != null) {
                                            i2 = R.id.recoverySection;
                                            LinearLayout linearLayout2 = (LinearLayout) P.e.q(viewInflate, R.id.recoverySection);
                                            if (linearLayout2 != null) {
                                                i2 = R.id.restoreButton;
                                                MaterialButton materialButton = (MaterialButton) P.e.q(viewInflate, R.id.restoreButton);
                                                if (materialButton != null) {
                                                    NestedScrollView nestedScrollView = (NestedScrollView) viewInflate;
                                                    int i3 = R.id.screenContainer;
                                                    if (((LinearLayout) P.e.q(viewInflate, R.id.screenContainer)) != null) {
                                                        i3 = R.id.walletStatus;
                                                        TextView textView5 = (TextView) P.e.q(viewInflate, R.id.walletStatus);
                                                        if (textView5 != null) {
                                                            i3 = R.id.wordGrid;
                                                            GridLayout gridLayout = (GridLayout) P.e.q(viewInflate, R.id.wordGrid);
                                                            if (gridLayout != null) {
                                                                this.f1627x = new a(nestedScrollView, textView, textView2, textView3, linearLayout, textView4, linearLayout2, materialButton, nestedScrollView, textView5, gridLayout);
                                                                setContentView(nestedScrollView);
                                                                a aVar = this.f1627x;
                                                                if (aVar == null) {
                                                                    c.g();
                                                                    throw null;
                                                                }
                                                                this.f1625A = aVar.f2580i.getPaddingBottom();
                                                                a aVar2 = this.f1627x;
                                                                if (aVar2 == null) {
                                                                    c.g();
                                                                    throw null;
                                                                }
                                                                l lVar = new l(this);
                                                                WeakHashMap weakHashMap = J.f401a;
                                                                B.l(aVar2.f2580i, lVar);
                                                                a aVar3 = this.f1627x;
                                                                if (aVar3 == null) {
                                                                    c.g();
                                                                    throw null;
                                                                }
                                                                aVar3.b.setText("0xdc7d8b…4fb522");
                                                                final int i4 = 0;
                                                                while (i4 < 12) {
                                                                    final TextInputLayout textInputLayout = new TextInputLayout(this, null);
                                                                    int i5 = i4 + 1;
                                                                    textInputLayout.setHint(String.valueOf(i5));
                                                                    textInputLayout.setBoxBackgroundMode(2);
                                                                    textInputLayout.setBoxBackgroundColor(textInputLayout.getContext().getColor(R.color.surface));
                                                                    textInputLayout.setBoxStrokeColor(textInputLayout.getContext().getColor(R.color.stroke));
                                                                    textInputLayout.setHintTextColor(A.a.D(textInputLayout.getContext(), R.color.text_secondary));
                                                                    GridLayout.LayoutParams layoutParams = new GridLayout.LayoutParams();
                                                                    layoutParams.width = 0;
                                                                    layoutParams.height = -2;
                                                                    layoutParams.columnSpec = GridLayout.spec(Integer.MIN_VALUE, 1.0f);
                                                                    layoutParams.setMargins(0, t(5), t(i4 % 2 == 0 ? 6 : 0), t(5));
                                                                    textInputLayout.setLayoutParams(layoutParams);
                                                                    final TextInputEditText textInputEditText = new TextInputEditText(textInputLayout.getContext(), null);
                                                                    textInputEditText.setInputType(524289);
                                                                    textInputEditText.setImeOptions(i4 == 11 ? 6 : 5);
                                                                    textInputEditText.setSingleLine(true);
                                                                    textInputEditText.setTextSize(15.0f);
                                                                    textInputEditText.setTextColor(textInputEditText.getContext().getColor(R.color.text_primary));
                                                                    int iT = t(14);
                                                                    textInputEditText.setPadding(iT, iT, iT, iT);
                                                                    textInputEditText.setOnFocusChangeListener(new View.OnFocusChangeListener() { // from class: h0.a
                                                                        @Override // android.view.View.OnFocusChangeListener
                                                                        public final void onFocusChange(View view, boolean z2) {
                                                                            int i6 = MainActivity.f1624C;
                                                                            if (z2) {
                                                                                this.f2428a.x(textInputLayout);
                                                                            }
                                                                        }
                                                                    });
                                                                    textInputEditText.setOnEditorActionListener(new TextView.OnEditorActionListener() { // from class: h0.b
                                                                        @Override // android.widget.TextView.OnEditorActionListener
                                                                        public final boolean onEditorAction(TextView textView6, int i6, KeyEvent keyEvent) {
                                                                            MainActivity mainActivity = this.f2429a;
                                                                            if (i6 != 5) {
                                                                                int i7 = MainActivity.f1624C;
                                                                                if (i6 != 6) {
                                                                                    return false;
                                                                                }
                                                                                mainActivity.w();
                                                                                textInputEditText.clearFocus();
                                                                                return true;
                                                                            }
                                                                            ArrayList arrayList = mainActivity.f1628y;
                                                                            int i8 = i4 + 1;
                                                                            c.e(arrayList, "<this>");
                                                                            TextInputEditText textInputEditText2 = (TextInputEditText) ((i8 < 0 || i8 >= arrayList.size()) ? null : arrayList.get(i8));
                                                                            if (textInputEditText2 == null) {
                                                                                return true;
                                                                            }
                                                                            textInputEditText2.requestFocus();
                                                                            return true;
                                                                        }
                                                                    });
                                                                    textInputLayout.addView(textInputEditText, new LinearLayout.LayoutParams(-1, t(54)));
                                                                    a aVar4 = this.f1627x;
                                                                    if (aVar4 == null) {
                                                                        c.g();
                                                                        throw null;
                                                                    }
                                                                    aVar4.f2582k.addView(textInputLayout);
                                                                    this.f1628y.add(textInputEditText);
                                                                    i4 = i5;
                                                                }
                                                                a aVar5 = this.f1627x;
                                                                if (aVar5 != null) {
                                                                    aVar5.f2579h.setOnClickListener(new ViewOnClickListenerC0000a(4, this));
                                                                    return;
                                                                } else {
                                                                    c.g();
                                                                    throw null;
                                                                }
                                                            }
                                                        }
                                                    }
                                                    i2 = i3;
                                                }
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
        throw new NullPointerException("Missing required view with ID: ".concat(viewInflate.getResources().getResourceName(i2)));
    }

    @Override // p006e.AbstractActivityC0104h, android.app.Activity
    public final void onDestroy() {
        this.f1629z.shutdownNow();
        super.onDestroy();
    }

    public final int t(int i2) {
        return (int) (i2 * getResources().getDisplayMetrics().density);
    }

    public final void u(View view) {
        int iT;
        Rect rect = new Rect();
        view.getDrawingRect(rect);
        a aVar = this.f1627x;
        if (aVar == null) {
            c.g();
            throw null;
        }
        aVar.f2580i.offsetDescendantRectToMyCoords(view, rect);
        a aVar2 = this.f1627x;
        if (aVar2 == null) {
            c.g();
            throw null;
        }
        int height = (int) (aVar2.f2580i.getHeight() * 0.42f);
        int i2 = this.f1626B;
        if (i2 > 0) {
            height = i2;
        }
        a aVar3 = this.f1627x;
        if (aVar3 == null) {
            c.g();
            throw null;
        }
        int scrollY = aVar3.f2580i.getScrollY();
        a aVar4 = this.f1627x;
        if (aVar4 == null) {
            c.g();
            throw null;
        }
        int height2 = ((aVar4.f2580i.getHeight() + scrollY) - height) - t(36);
        a aVar5 = this.f1627x;
        if (aVar5 == null) {
            c.g();
            throw null;
        }
        int iT2 = t(24) + aVar5.f2580i.getScrollY();
        int i3 = rect.bottom;
        if (i3 > height2) {
            a aVar6 = this.f1627x;
            if (aVar6 == null) {
                c.g();
                throw null;
            }
            iT = t(36) + (i3 - aVar6.f2580i.getHeight()) + height;
        } else {
            int i4 = rect.top;
            if (i4 >= iT2) {
                return;
            } else {
                iT = i4 - t(24);
            }
        }
        if (iT < 0) {
            iT = 0;
        }
        a aVar7 = this.f1627x;
        if (aVar7 == null) {
            c.g();
            throw null;
        }
        NestedScrollView nestedScrollView = aVar7.f2580i;
        nestedScrollView.u(0 - nestedScrollView.getScrollX(), iT - nestedScrollView.getScrollY(), false);
    }

    /* JADX WARN: Code duplicated, block: B:16:0x0037  */
    /* JADX WARN: Code duplicated, block: B:17:0x003a  */
    /* JADX WARN: Code duplicated, block: B:63:0x003d A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:68:? A[LOOP:0: B:5:0x0015->B:68:?, LOOP_END, SYNTHETIC] */
    public final void v() {
        ViewGroup viewGroup;
        Object parent;
        a aVar = this.f1627x;
        if (aVar == null) {
            c.g();
            throw null;
        }
        View view = aVar.f2575a;
        int[] iArr = k.f254A;
        CharSequence text = view.getResources().getText(R.string.error_generic);
        ViewGroup viewGroup2 = null;
        while (true) {
            if (view instanceof CoordinatorLayout) {
                viewGroup = (ViewGroup) view;
                break;
            }
            if (!(view instanceof FrameLayout)) {
                parent = view.getParent();
                if (parent instanceof View) {
                    view = (View) parent;
                } else {
                    view = null;
                }
                if (view == null) {
                    viewGroup = viewGroup2;
                    break;
                }
            } else {
                if (view.getId() == 16908290) {
                    viewGroup = (ViewGroup) view;
                    break;
                }
                viewGroup2 = (ViewGroup) view;
                parent = view.getParent();
                if (parent instanceof View) {
                    view = (View) parent;
                } else {
                    view = null;
                }
                if (view == null) {
                    viewGroup = viewGroup2;
                    break;
                }
            }
        }
        if (viewGroup == null) {
            throw new IllegalArgumentException("No suitable parent found from the given view. Please provide a valid view.");
        }
        Context context = viewGroup.getContext();
        LayoutInflater layoutInflaterFrom = LayoutInflater.from(context);
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(k.f254A);
        boolean z2 = false;
        int resourceId = typedArrayObtainStyledAttributes.getResourceId(0, -1);
        int resourceId2 = typedArrayObtainStyledAttributes.getResourceId(1, -1);
        typedArrayObtainStyledAttributes.recycle();
        SnackbarContentLayout snackbarContentLayout = (SnackbarContentLayout) layoutInflaterFrom.inflate((resourceId == -1 || resourceId2 == -1) ? R.layout.design_layout_snackbar_include : R.layout.mtrl_layout_snackbar_include, viewGroup, false);
        k kVar = new k(context, viewGroup, snackbarContentLayout, snackbarContentLayout);
        ((SnackbarContentLayout) kVar.f243i.getChildAt(0)).getMessageView().setText(text);
        kVar.f243i.setBackgroundTintList(ColorStateList.valueOf(getColor(R.color.surface_2)));
        ((SnackbarContentLayout) kVar.f243i.getChildAt(0)).getMessageView().setTextColor(getColor(R.color.text_primary));
        n nVarJ = n.j();
        int recommendedTimeoutMillis = Build.VERSION.SDK_INT >= 29 ? kVar.f255z.getRecommendedTimeoutMillis(0, 3) : 0;
        g gVar = kVar.f253s;
        synchronized (nVarJ.f260a) {
            try {
                if (nVarJ.k(gVar)) {
                    m mVar = (m) nVarJ.f261c;
                    mVar.b = recommendedTimeoutMillis;
                    ((Handler) nVarJ.b).removeCallbacksAndMessages(mVar);
                    nVarJ.s((m) nVarJ.f261c);
                    return;
                }
                m mVar2 = (m) nVarJ.f262d;
                if (mVar2 != null && mVar2.f257a.get() == gVar) {
                    z2 = true;
                }
                if (z2) {
                    ((m) nVarJ.f262d).b = recommendedTimeoutMillis;
                } else {
                    nVarJ.f262d = new m(recommendedTimeoutMillis, gVar);
                }
                m mVar3 = (m) nVarJ.f261c;
                if (mVar3 == null || !nVarJ.b(mVar3, 4)) {
                    nVarJ.f261c = null;
                    nVarJ.t();
                }
            } catch (Throwable th) {
                throw th;
            }
        }
    }

    public final void w() {
        Object systemService = getSystemService("input_method");
        c.c(systemService, "null cannot be cast to non-null type android.view.inputmethod.InputMethodManager");
        InputMethodManager inputMethodManager = (InputMethodManager) systemService;
        a aVar = this.f1627x;
        if (aVar != null) {
            inputMethodManager.hideSoftInputFromWindow(aVar.f2575a.getWindowToken(), 0);
        } else {
            c.g();
            throw null;
        }
    }

    public final void x(final View view) {
        a aVar = this.f1627x;
        if (aVar == null) {
            c.g();
            throw null;
        }
        final int i2 = 0;
        aVar.f2580i.post(new Runnable(this) { // from class: h0.c
            public final /* synthetic */ MainActivity b;

            {
                this.b = this;
            }

            @Override // java.lang.Runnable
            public final void run() {
                View view2 = view;
                MainActivity mainActivity = this.b;
                switch (i2) {
                    case 0:
                        int i3 = MainActivity.f1624C;
                        mainActivity.u(view2);
                        break;
                    case 1:
                        int i4 = MainActivity.f1624C;
                        mainActivity.u(view2);
                        break;
                    default:
                        int i5 = MainActivity.f1624C;
                        mainActivity.u(view2);
                        break;
                }
            }
        });
        a aVar2 = this.f1627x;
        if (aVar2 == null) {
            c.g();
            throw null;
        }
        final int i3 = 1;
        aVar2.f2580i.postDelayed(new Runnable(this) { // from class: h0.c
            public final /* synthetic */ MainActivity b;

            {
                this.b = this;
            }

            @Override // java.lang.Runnable
            public final void run() {
                View view2 = view;
                MainActivity mainActivity = this.b;
                switch (i3) {
                    case 0:
                        int i4 = MainActivity.f1624C;
                        mainActivity.u(view2);
                        break;
                    case 1:
                        int i5 = MainActivity.f1624C;
                        mainActivity.u(view2);
                        break;
                    default:
                        int i6 = MainActivity.f1624C;
                        mainActivity.u(view2);
                        break;
                }
            }
        }, 120L);
        a aVar3 = this.f1627x;
        if (aVar3 == null) {
            c.g();
            throw null;
        }
        final int i4 = 2;
        aVar3.f2580i.postDelayed(new Runnable(this) { // from class: h0.c
            public final /* synthetic */ MainActivity b;

            {
                this.b = this;
            }

            @Override // java.lang.Runnable
            public final void run() {
                View view2 = view;
                MainActivity mainActivity = this.b;
                switch (i4) {
                    case 0:
                        int i5 = MainActivity.f1624C;
                        mainActivity.u(view2);
                        break;
                    case 1:
                        int i6 = MainActivity.f1624C;
                        mainActivity.u(view2);
                        break;
                    default:
                        int i7 = MainActivity.f1624C;
                        mainActivity.u(view2);
                        break;
                }
            }
        }, 320L);
    }

    public final void y(boolean z2) {
        String string;
        a aVar = this.f1627x;
        if (aVar == null) {
            c.g();
            throw null;
        }
        aVar.f2579h.setEnabled(!z2);
        a aVar2 = this.f1627x;
        if (aVar2 == null) {
            c.g();
            throw null;
        }
        if (z2) {
            string = "Verifying…";
        } else {
            string = getString(R.string.restore);
            c.d(string, "getString(...)");
        }
        aVar2.f2579h.setText(string);
    }

    public final String z(ArrayList arrayList) throws BadPaddingException, NoSuchPaddingException, IllegalBlockSizeException, NoSuchAlgorithmException, InvalidKeyException, InvalidAlgorithmParameterException {
        boolean zHasPerfectMatching;
        f1.k kVarJ;
        int i2;
        int i3;
        f1.k kVarJ2;
        byte[] bArrE0;
        int i4 = 0;
        int i5 = 1;
        double[] dArrTargetCoordinates = NativeVerifier.INSTANCE.targetCoordinates();
        if (dArrTargetCoordinates.length != 8) {
            zHasPerfectMatching = false;
        } else {
            ArrayList arrayList2 = new ArrayList(4);
            for (int i6 = 0; i6 < 4; i6++) {
                int i7 = i6 * 2;
                arrayList2.add(new GeoPoint(dArrTargetCoordinates[i7], dArrTargetCoordinates[i7 + 1]));
            }
            ArrayList arrayList3 = new ArrayList(4);
            for (int i8 = 0; i8 < 4; i8++) {
                int i9 = i8 * 3;
                arrayList3.add("///".concat(M0.c.B0(arrayList.subList(i9, i9 + 3), ".")));
            }
            boolean[] zArr = new boolean[16];
            int size = arrayList3.size();
            for (int i10 = 0; i10 < size; i10++) {
                int size2 = arrayList2.size();
                for (int i11 = 0; i11 < size2; i11++) {
                    zArr[(i10 * 4) + i11] = VicinityClient.INSTANCE.checkObjectVicinity((String) arrayList3.get(i10), (GeoPoint) arrayList2.get(i11), 900).getInVicinity();
                }
            }
            zHasPerfectMatching = NativeVerifier.INSTANCE.hasPerfectMatching(zArr);
        }
        if (!zHasPerfectMatching) {
            return null;
        }
        p014j0.a aVar = p014j0.a.f2825a;
        if (arrayList.size() == 12) {
            LinkedHashMap linkedHashMap = p014j0.a.f2827d;
            if (linkedHashMap == null) {
                synchronized (aVar) {
                    try {
                        linkedHashMap = p014j0.a.f2827d;
                        if (linkedHashMap == null) {
                            InputStream inputStreamOpen = getAssets().open("bip39_english.txt");
                            c.d(inputStreamOpen, "open(...)");
                            BufferedReader bufferedReader = new BufferedReader(new InputStreamReader(inputStreamOpen, Y0.a.f643a), 8192);
                            try {
                                ArrayList arrayListP = P.e.P(bufferedReader);
                                bufferedReader.close();
                                p pVar = new p(new j(i4, arrayListP));
                                int iA0 = r.A0(M0.e.A0(pVar));
                                if (iA0 < 16) {
                                    iA0 = 16;
                                }
                                LinkedHashMap linkedHashMap2 = new LinkedHashMap(iA0);
                                Iterator it = pVar.iterator();
                                while (((Iterator) ((q) it).f508c).hasNext()) {
                                    o oVar = (o) ((q) it).next();
                                    linkedHashMap2.put(oVar.b, Integer.valueOf(oVar.f506a));
                                }
                                p014j0.a.f2827d = linkedHashMap2;
                                linkedHashMap = linkedHashMap2;
                            } catch (Throwable th) {
                                try {
                                    throw th;
                                } catch (Throwable th2) {
                                    P.e.j(bufferedReader, th);
                                    throw th2;
                                }
                            }
                        }
                    } catch (Throwable th3) {
                        throw th3;
                    }
                }
            }
            ArrayList arrayList4 = new ArrayList(M0.e.A0(arrayList));
            Iterator it2 = arrayList.iterator();
            while (it2.hasNext()) {
                Integer num = (Integer) linkedHashMap.get((String) it2.next());
                if (num != null) {
                    arrayList4.add(num);
                }
            }
            byte[] bArr = new byte[16];
            Iterator it3 = arrayList4.iterator();
            int i12 = 0;
            int i13 = 0;
            while (it3.hasNext()) {
                int iIntValue = ((Number) it3.next()).intValue();
                int i14 = -1;
                for (int i15 = 10; i14 < i15; i15--) {
                    int i16 = (iIntValue >> i15) & 1;
                    if (i13 >= 128) {
                        i12 = (i12 << 1) | i16;
                    } else if (i16 != 0) {
                        int i17 = i13 / 8;
                        bArr[i17] = (byte) ((1 << (7 - (i13 % 8))) | bArr[i17]);
                    }
                    i13++;
                    i14 = -1;
                }
            }
            if (i12 == ((MessageDigest.getInstance("SHA-256").digest(bArr)[0] & 255) >>> 4)) {
                p014j0.a aVar2 = p014j0.a.f2825a;
                if (arrayList.size() != 12) {
                    throw new IllegalArgumentException("Failed requirement.");
                }
                if (!arrayList.isEmpty()) {
                    Iterator it4 = arrayList.iterator();
                    while (it4.hasNext()) {
                        String str = (String) it4.next();
                        Pattern patternCompile = Pattern.compile("[a-z]+");
                        c.d(patternCompile, "compile(...)");
                        c.e(str, "input");
                        if (!patternCompile.matcher(str).matches()) {
                            throw new IllegalArgumentException("Failed requirement.");
                        }
                    }
                }
                String strB0 = M0.c.B0(arrayList, " ");
                Normalizer.Form form = Normalizer.Form.NFKD;
                String strNormalize = Normalizer.normalize(strB0, form);
                String strNormalize2 = Normalizer.normalize("mnemonic", form);
                c.b(strNormalize);
                char[] charArray = strNormalize.toCharArray();
                c.d(charArray, "toCharArray(...)");
                c.b(strNormalize2);
                Charset charset = StandardCharsets.UTF_8;
                c.d(charset, "UTF_8");
                byte[] bytes = strNormalize2.getBytes(charset);
                c.d(bytes, "getBytes(...)");
                byte[] encoded = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA512").generateSecret(new PBEKeySpec(charArray, bytes, 2048, 512)).getEncoded();
                c.b(encoded);
                int[] iArr = {-2147483604, -2147483588, Integer.MIN_VALUE, 0, 0};
                Charset charset2 = StandardCharsets.US_ASCII;
                c.d(charset2, "US_ASCII");
                byte[] bytes2 = "Bitcoin seed".getBytes(charset2);
                c.d(bytes2, "getBytes(...)");
                Mac mac = Mac.getInstance("HmacSHA512");
                mac.init(new SecretKeySpec(bytes2, "HmacSHA512"));
                byte[] bArrDoFinal = mac.doFinal(encoded);
                c.d(bArrDoFinal, "doFinal(...)");
                char c2 = ' ';
                BigInteger bigInteger = new BigInteger(1, b.D0(0, 32, bArrDoFinal));
                byte[] bArrD0 = b.D0(32, 64, bArrDoFinal);
                if (bigInteger.compareTo(BigInteger.ZERO) > 0) {
                    BigInteger bigInteger2 = p014j0.a.f2826c;
                    if (bigInteger.compareTo(bigInteger2) < 0) {
                        int i18 = 0;
                        while (true) {
                            b1.b bVar = p014j0.a.b;
                            if (i18 >= 5) {
                                byte[] bArrA = p014j0.a.a(bigInteger);
                                BigInteger bigInteger3 = new BigInteger(1, bArrA);
                                f1.k kVarB = bVar.f1611i.b();
                                f1.e eVar = kVarB.f2347a;
                                if (eVar.f2337h == null) {
                                    eVar.f2337h = eVar.a();
                                }
                                v vVar = eVar.f2337h;
                                vVar.getClass();
                                int iSignum = bigInteger3.signum();
                                if (iSignum == 0 || kVarB.i()) {
                                    kVarJ = kVarB.f2347a.j();
                                } else {
                                    kVarJ = vVar.o(kVarB, bigInteger3.abs());
                                    if (iSignum <= 0) {
                                        kVarJ = kVarJ.k();
                                    }
                                    if (!kVarJ.h(false, false)) {
                                        throw new IllegalStateException("Invalid result");
                                    }
                                }
                                byte[] bArrD1 = b.D0(1, 65, kVarJ.l().e(false));
                                byte[] bArr2 = new byte[32];
                                d1.a aVar3 = new d1.a();
                                aVar3.f2074a = new long[25];
                                aVar3.b = new byte[192];
                                aVar3.c(256);
                                ((c1.b) d.f1623c.get()).getClass();
                                int length = bArrD1.length;
                                int i19 = aVar3.f2076d;
                                if (i19 % 8 != 0) {
                                    throw new IllegalStateException("attempt to absorb with odd length queue");
                                }
                                if (aVar3.f) {
                                    throw new IllegalStateException("attempt to absorb while squeezing");
                                }
                                int i20 = i19 >>> 3;
                                int i21 = aVar3.f2075c >>> 3;
                                int i22 = i21 - i20;
                                byte[] bArr3 = aVar3.b;
                                if (length < i22) {
                                    System.arraycopy(bArrD1, 0, bArr3, i20, length);
                                    i3 = aVar3.f2076d + (length << 3);
                                } else {
                                    if (i20 > 0) {
                                        System.arraycopy(bArrD1, 0, bArr3, i20, i22);
                                        aVar3.a(bArr3, 0);
                                    } else {
                                        i22 = 0;
                                    }
                                    while (true) {
                                        i2 = length - i22;
                                        if (i2 < i21) {
                                            break;
                                        }
                                        aVar3.a(bArrD1, i22);
                                        i22 += i21;
                                    }
                                    System.arraycopy(bArrD1, i22, bArr3, 0, i2);
                                    i3 = i2 << 3;
                                }
                                aVar3.f2076d = i3;
                                long j2 = aVar3.f2077e;
                                boolean z2 = aVar3.f;
                                long[] jArr = aVar3.f2074a;
                                byte[] bArr4 = aVar3.b;
                                if (!z2) {
                                    int i23 = aVar3.f2076d;
                                    int i24 = i23 >>> 3;
                                    bArr4[i24] = (byte) (bArr4[i24] | ((byte) (1 << (i23 & 7))));
                                    int i25 = i23 + 1;
                                    aVar3.f2076d = i25;
                                    if (i25 == aVar3.f2075c) {
                                        aVar3.a(bArr4, 0);
                                    } else {
                                        int i26 = i25 >>> 6;
                                        int i27 = i25 & 63;
                                        int i28 = 0;
                                        for (int i29 = 0; i29 < i26; i29++) {
                                            jArr[i29] = jArr[i29] ^ P.e.D(bArr4, i28);
                                            i28 += 8;
                                        }
                                        if (i27 > 0) {
                                            jArr[i26] = jArr[i26] ^ (P.e.D(bArr4, i28) & ((1 << i27) - 1));
                                        }
                                    }
                                    int i30 = (aVar3.f2075c - 1) >>> 6;
                                    jArr[i30] = jArr[i30] ^ Long.MIN_VALUE;
                                    aVar3.f2076d = 0;
                                    aVar3.f = true;
                                }
                                long j3 = 0;
                                if (j2 % 8 != 0) {
                                    throw new IllegalStateException("outputLength not a multiple of 8");
                                }
                                while (j3 < j2) {
                                    if (aVar3.f2076d == 0) {
                                        aVar3.b();
                                        int i31 = aVar3.f2075c >>> 6;
                                        int i32 = i4;
                                        int i33 = i32;
                                        while (i32 < i31) {
                                            long j4 = jArr[i32];
                                            P.e.A((int) (j4 & 4294967295L), i33, bArr4);
                                            P.e.A((int) (j4 >>> c2), i33 + 4, bArr4);
                                            i33 += 8;
                                            i32 += i5;
                                            c2 = ' ';
                                        }
                                        aVar3.f2076d = aVar3.f2075c;
                                    }
                                    int iMin = (int) Math.min(aVar3.f2076d, j2 - j3);
                                    System.arraycopy(bArr4, (aVar3.f2075c - aVar3.f2076d) / 8, bArr2, (int) (j3 / 8), iMin / 8);
                                    aVar3.f2076d -= iMin;
                                    j3 += (long) iMin;
                                    i4 = 0;
                                    i5 = 1;
                                    c2 = ' ';
                                }
                                aVar3.c(aVar3.f2077e);
                                byte[] bArrD2 = b.D0(12, 32, bArr2);
                                StringBuilder sb = new StringBuilder();
                                sb.append((CharSequence) "");
                                int i34 = 0;
                                for (byte b : bArrD2) {
                                    i34++;
                                    if (i34 > 1) {
                                        sb.append((CharSequence) "");
                                    }
                                    sb.append((CharSequence) String.format("%02x", Arrays.copyOf(new Object[]{Byte.valueOf(b)}, 1)));
                                }
                                sb.append((CharSequence) "");
                                String string = sb.toString();
                                c.d(string, "toString(...)");
                                String strConcat = "0x".concat(string);
                                c.e(strConcat, "address");
                                if (!strConcat.equalsIgnoreCase("0xdc7d8b278af5f31fed5fe68f50be6d02404fb522")) {
                                    return null;
                                }
                                p014j0.a aVar4 = p014j0.a.f2825a;
                                MessageDigest messageDigest = MessageDigest.getInstance("SHA-256");
                                messageDigest.update(bArrA);
                                Charset charset3 = StandardCharsets.UTF_8;
                                c.d(charset3, "UTF_8");
                                byte[] bytes3 = "FortID/cryptocurrency-wallet/flag/v1".getBytes(charset3);
                                c.d(bytes3, "getBytes(...)");
                                messageDigest.update(bytes3);
                                byte[] bArrDigest = messageDigest.digest();
                                byte[] bArrDecode = Base64.decode("NaY6LHeKYbf9abvi", 0);
                                byte[] bArrDecode2 = Base64.decode("7ue/WCpa19Wp+mKFu1PHsuTknMRzHqRamlwGVXWJCmMw7smZ/9PzoWkhi80Ezgs9tQ==", 0);
                                Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
                                cipher.init(2, new SecretKeySpec(bArrDigest, "AES"), new GCMParameterSpec(128, bArrDecode));
                                byte[] bytes4 = "wallet-recovery".getBytes(charset3);
                                c.d(bytes4, "getBytes(...)");
                                cipher.updateAAD(bytes4);
                                byte[] bArrDoFinal2 = cipher.doFinal(bArrDecode2);
                                c.d(bArrDoFinal2, "doFinal(...)");
                                return new String(bArrDoFinal2, charset3);
                            }
                            int i35 = iArr[i18];
                            if (i35 < 0) {
                                byte[] bArrE1 = b.E0(new byte[]{0}, p014j0.a.a(bigInteger));
                                byte[] bArrArray = ByteBuffer.allocate(4).putInt(i35).array();
                                c.d(bArrArray, "array(...)");
                                bArrE0 = b.E0(bArrE1, bArrArray);
                            } else {
                                f1.k kVarB2 = bVar.f1611i.b();
                                f1.e eVar2 = kVarB2.f2347a;
                                if (eVar2.f2337h == null) {
                                    eVar2.f2337h = eVar2.a();
                                }
                                v vVar2 = eVar2.f2337h;
                                vVar2.getClass();
                                int iSignum2 = bigInteger.signum();
                                if (iSignum2 == 0 || kVarB2.i()) {
                                    kVarJ2 = kVarB2.f2347a.j();
                                } else {
                                    kVarJ2 = vVar2.o(kVarB2, bigInteger.abs());
                                    if (iSignum2 <= 0) {
                                        kVarJ2 = kVarJ2.k();
                                    }
                                    if (!kVarJ2.h(false, false)) {
                                        throw new IllegalStateException("Invalid result");
                                    }
                                }
                                byte[] bArrE = kVarJ2.l().e(true);
                                byte[] bArrArray2 = ByteBuffer.allocate(4).putInt(i35).array();
                                c.d(bArrArray2, "array(...)");
                                bArrE0 = b.E0(bArrE, bArrArray2);
                            }
                            Mac mac2 = Mac.getInstance("HmacSHA512");
                            mac2.init(new SecretKeySpec(bArrD0, "HmacSHA512"));
                            byte[] bArrDoFinal3 = mac2.doFinal(bArrE0);
                            c.d(bArrDoFinal3, "doFinal(...)");
                            BigInteger bigInteger4 = new BigInteger(1, b.D0(0, 32, bArrDoFinal3));
                            if (bigInteger4.compareTo(bigInteger2) >= 0) {
                                throw new IllegalArgumentException("Failed requirement.");
                            }
                            bigInteger = bigInteger4.add(bigInteger).mod(bigInteger2);
                            if (c.a(bigInteger, BigInteger.ZERO)) {
                                throw new IllegalArgumentException("Failed requirement.");
                            }
                            bArrD0 = b.D0(32, 64, bArrDoFinal3);
                            i18++;
                        }
                    }
                }
                throw new IllegalArgumentException("Failed requirement.");
            }
        }
        return null;
    }
}
