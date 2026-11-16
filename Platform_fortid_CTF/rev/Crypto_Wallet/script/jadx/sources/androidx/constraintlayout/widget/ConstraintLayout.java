package androidx.constraintlayout.widget;

import B.i;
import K.C0018j;
import android.content.Context;
import android.content.res.Resources;
import android.content.res.TypedArray;
import android.content.res.XmlResourceParser;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.util.AttributeSet;
import android.util.Log;
import android.util.SparseArray;
import android.view.View;
import android.view.ViewGroup;
import com.google.android.material.datepicker.l;
import java.io.IOException;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashMap;
import java.util.Iterator;
import org.xmlpull.v1.XmlPullParserException;
import p032t.d;
import p032t.e;
import p034u.h;
import p034u.j;
import p036v.c;
import p036v.f;
import p036v.g;
import p036v.m;
import p036v.n;
import p036v.o;
import p036v.q;

/* JADX INFO: loaded from: classes.dex */
public class ConstraintLayout extends ViewGroup {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final SparseArray f1120a;
    public final ArrayList b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final e f1121c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public int f1122d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public int f1123e;
    public int f;
    public int g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public boolean f1124h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public int f1125i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public m f1126j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public i f1127k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public int f1128l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public HashMap f1129m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public final SparseArray f1130n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public final f f1131o;

    public ConstraintLayout(Context context, AttributeSet attributeSet) {
        super(context, attributeSet);
        this.f1120a = new SparseArray();
        this.b = new ArrayList(4);
        this.f1121c = new e();
        this.f1122d = 0;
        this.f1123e = 0;
        this.f = Integer.MAX_VALUE;
        this.g = Integer.MAX_VALUE;
        this.f1124h = true;
        this.f1125i = 263;
        this.f1126j = null;
        this.f1127k = null;
        this.f1128l = -1;
        this.f1129m = new HashMap();
        this.f1130n = new SparseArray();
        this.f1131o = new f(this);
        c(attributeSet, 0);
    }

    public static p036v.e a() {
        p036v.e eVar = new p036v.e(-2, -2);
        eVar.f3334a = -1;
        eVar.b = -1;
        eVar.f3337c = -1.0f;
        eVar.f3339d = -1;
        eVar.f3341e = -1;
        eVar.f = -1;
        eVar.g = -1;
        eVar.f3344h = -1;
        eVar.f3346i = -1;
        eVar.f3348j = -1;
        eVar.f3350k = -1;
        eVar.f3352l = -1;
        eVar.f3353m = -1;
        eVar.f3354n = 0;
        eVar.f3355o = 0.0f;
        eVar.f3356p = -1;
        eVar.f3357q = -1;
        eVar.f3358r = -1;
        eVar.f3359s = -1;
        eVar.f3360t = -1;
        eVar.f3361u = -1;
        eVar.f3362v = -1;
        eVar.f3363w = -1;
        eVar.f3364x = -1;
        eVar.f3365y = -1;
        eVar.f3366z = 0.5f;
        eVar.f3309A = 0.5f;
        eVar.f3310B = null;
        eVar.f3311C = 1;
        eVar.f3312D = -1.0f;
        eVar.f3313E = -1.0f;
        eVar.F = 0;
        eVar.f3314G = 0;
        eVar.f3315H = 0;
        eVar.f3316I = 0;
        eVar.f3317J = 0;
        eVar.f3318K = 0;
        eVar.f3319L = 0;
        eVar.f3320M = 0;
        eVar.f3321N = 1.0f;
        eVar.f3322O = 1.0f;
        eVar.f3323P = -1;
        eVar.f3324Q = -1;
        eVar.f3325R = -1;
        eVar.f3326S = false;
        eVar.f3327T = false;
        eVar.f3328U = null;
        eVar.f3329V = true;
        eVar.f3330W = true;
        eVar.f3331X = false;
        eVar.f3332Y = false;
        eVar.f3333Z = false;
        eVar.f3335a0 = -1;
        eVar.f3336b0 = -1;
        eVar.f3338c0 = -1;
        eVar.f3340d0 = -1;
        eVar.f3342e0 = -1;
        eVar.f3343f0 = -1;
        eVar.g0 = 0.5f;
        eVar.f3351k0 = new d();
        return eVar;
    }

    private int getPaddingWidth() {
        int iMax = Math.max(0, getPaddingRight()) + Math.max(0, getPaddingLeft());
        int iMax2 = Math.max(0, getPaddingEnd()) + Math.max(0, getPaddingStart());
        return iMax2 > 0 ? iMax2 : iMax;
    }

    public final d b(View view) {
        if (view == this) {
            return this.f1121c;
        }
        if (view == null) {
            return null;
        }
        return ((p036v.e) view.getLayoutParams()).f3351k0;
    }

    public final void c(AttributeSet attributeSet, int i2) {
        e eVar = this.f1121c;
        eVar.f3077U = this;
        f fVar = this.f1131o;
        eVar.g0 = fVar;
        eVar.f3111f0.f = fVar;
        this.f1120a.put(getId(), this);
        this.f1126j = null;
        if (attributeSet != null) {
            TypedArray typedArrayObtainStyledAttributes = getContext().obtainStyledAttributes(attributeSet, q.b, i2, 0);
            int indexCount = typedArrayObtainStyledAttributes.getIndexCount();
            for (int i3 = 0; i3 < indexCount; i3++) {
                int index = typedArrayObtainStyledAttributes.getIndex(i3);
                if (index == 9) {
                    this.f1122d = typedArrayObtainStyledAttributes.getDimensionPixelOffset(index, this.f1122d);
                } else if (index == 10) {
                    this.f1123e = typedArrayObtainStyledAttributes.getDimensionPixelOffset(index, this.f1123e);
                } else if (index == 7) {
                    this.f = typedArrayObtainStyledAttributes.getDimensionPixelOffset(index, this.f);
                } else if (index == 8) {
                    this.g = typedArrayObtainStyledAttributes.getDimensionPixelOffset(index, this.g);
                } else if (index == 89) {
                    this.f1125i = typedArrayObtainStyledAttributes.getInt(index, this.f1125i);
                } else if (index == 38) {
                    int resourceId = typedArrayObtainStyledAttributes.getResourceId(index, 0);
                    if (resourceId != 0) {
                        try {
                            d(resourceId);
                        } catch (Resources.NotFoundException unused) {
                            this.f1127k = null;
                        }
                    }
                } else if (index == 18) {
                    int resourceId2 = typedArrayObtainStyledAttributes.getResourceId(index, 0);
                    try {
                        m mVar = new m();
                        this.f1126j = mVar;
                        mVar.e(getContext(), resourceId2);
                    } catch (Resources.NotFoundException unused2) {
                        this.f1126j = null;
                    }
                    this.f1128l = resourceId2;
                }
            }
            typedArrayObtainStyledAttributes.recycle();
        }
        int i4 = this.f1125i;
        eVar.f3120p0 = i4;
        p030s.e.f3001p = (i4 & 256) == 256;
    }

    @Override // android.view.ViewGroup
    public final boolean checkLayoutParams(ViewGroup.LayoutParams layoutParams) {
        return layoutParams instanceof p036v.e;
    }

    /* JADX WARN: Code duplicated, block: B:32:0x0077  */
    /* JADX WARN: Failed to restore switch over string. Please report as a decompilation issue */
    public final void d(int i2) {
        byte b;
        Context context = getContext();
        i iVar = new i(22, false);
        iVar.b = new SparseArray();
        iVar.f24c = new SparseArray();
        XmlResourceParser xml = context.getResources().getXml(i2);
        try {
            l lVar = null;
            for (int eventType = xml.getEventType(); eventType != 1; eventType = xml.next()) {
                if (eventType == 0) {
                    xml.getName();
                } else if (eventType == 2) {
                    String name = xml.getName();
                    switch (name.hashCode()) {
                        case -1349929691:
                            if (name.equals("ConstraintSet")) {
                                b = 4;
                            } else {
                                b = -1;
                            }
                            break;
                        case 80204913:
                            if (name.equals("State")) {
                                b = 2;
                            } else {
                                b = -1;
                            }
                            break;
                        case 1382829617:
                            if (name.equals("StateSet")) {
                                b = 1;
                            } else {
                                b = -1;
                            }
                            break;
                        case 1657696882:
                            if (name.equals("layoutDescription")) {
                                b = 0;
                            } else {
                                b = -1;
                            }
                            break;
                        case 1901439077:
                            if (name.equals("Variant")) {
                                b = 3;
                            } else {
                                b = -1;
                            }
                            break;
                        default:
                            b = -1;
                            break;
                    }
                    if (b != 0 && b != 1) {
                        if (b == 2) {
                            lVar = new l(context, xml);
                            ((SparseArray) iVar.b).put(lVar.b, lVar);
                        } else if (b == 3) {
                            g gVar = new g(context, xml);
                            if (lVar != null) {
                                ((ArrayList) lVar.f1785a).add(gVar);
                            }
                        } else if (b != 4) {
                            Log.v("ConstraintLayoutStates", "unknown tag " + name);
                        } else {
                            iVar.H(context, xml);
                        }
                    }
                }
            }
        } catch (IOException e2) {
            e2.printStackTrace();
        } catch (XmlPullParserException e3) {
            e3.printStackTrace();
        }
        this.f1127k = iVar;
    }

    @Override // android.view.ViewGroup, android.view.View
    public final void dispatchDraw(Canvas canvas) {
        Object tag;
        int size;
        ArrayList arrayList = this.b;
        if (arrayList != null && (size = arrayList.size()) > 0) {
            for (int i2 = 0; i2 < size; i2++) {
                ((c) arrayList.get(i2)).getClass();
            }
        }
        super.dispatchDraw(canvas);
        if (isInEditMode()) {
            int childCount = getChildCount();
            float width = getWidth();
            float height = getHeight();
            for (int i3 = 0; i3 < childCount; i3++) {
                View childAt = getChildAt(i3);
                if (childAt.getVisibility() != 8 && (tag = childAt.getTag()) != null && (tag instanceof String)) {
                    String[] strArrSplit = ((String) tag).split(",");
                    if (strArrSplit.length == 4) {
                        int i4 = Integer.parseInt(strArrSplit[0]);
                        int i5 = Integer.parseInt(strArrSplit[1]);
                        int i6 = Integer.parseInt(strArrSplit[2]);
                        int i7 = (int) ((i4 / 1080.0f) * width);
                        int i8 = (int) ((i5 / 1920.0f) * height);
                        int i9 = (int) ((Integer.parseInt(strArrSplit[3]) / 1920.0f) * height);
                        Paint paint = new Paint();
                        paint.setColor(-65536);
                        float f = i7;
                        float f2 = i8;
                        float f3 = i7 + ((int) ((i6 / 1080.0f) * width));
                        canvas.drawLine(f, f2, f3, f2, paint);
                        float f4 = i8 + i9;
                        canvas.drawLine(f3, f2, f3, f4, paint);
                        canvas.drawLine(f3, f4, f, f4, paint);
                        canvas.drawLine(f, f4, f, f2, paint);
                        paint.setColor(-16711936);
                        canvas.drawLine(f, f2, f3, f4, paint);
                        canvas.drawLine(f, f4, f3, f2, paint);
                    }
                }
            }
        }
    }

    /* JADX WARN: Code duplicated, block: B:162:0x02e3  */
    /* JADX WARN: Code duplicated, block: B:164:0x02f9  */
    /* JADX WARN: Code duplicated, block: B:166:0x02fc  */
    /* JADX WARN: Code duplicated, block: B:171:0x0318  */
    /* JADX WARN: Code duplicated, block: B:180:0x0335  */
    /* JADX WARN: Code duplicated, block: B:376:0x0364 A[SYNTHETIC] */
    public final void e(e eVar, int i2, int i3, int i4) {
        int iMin;
        int iMax;
        int iMin2;
        int iMax2;
        int i5;
        int i6;
        C0018j c0018j;
        f fVar;
        int i7;
        int i8;
        int i9;
        int i10;
        boolean zD;
        C0018j c0018j2;
        int i11;
        e eVar2;
        boolean z2;
        ArrayList arrayList;
        int i12;
        f fVar2;
        f fVar3;
        boolean z3;
        C0018j c0018j3;
        int i13;
        int i14;
        int i15;
        int i16;
        int i17;
        int[] iArr;
        int i18;
        int i19;
        boolean z4;
        Iterator it;
        boolean z5;
        p034u.m mVar;
        e eVar3 = eVar;
        int mode = View.MeasureSpec.getMode(i3);
        int size = View.MeasureSpec.getSize(i3);
        int mode2 = View.MeasureSpec.getMode(i4);
        int size2 = View.MeasureSpec.getSize(i4);
        int iMax3 = Math.max(0, getPaddingTop());
        int iMax4 = Math.max(0, getPaddingBottom());
        int i20 = iMax3 + iMax4;
        int paddingWidth = getPaddingWidth();
        f fVar4 = this.f1131o;
        fVar4.b = iMax3;
        fVar4.f3368c = iMax4;
        fVar4.f3369d = paddingWidth;
        fVar4.f3370e = i20;
        fVar4.f = i3;
        fVar4.g = i4;
        int iMax5 = Math.max(0, getPaddingStart());
        int iMax6 = Math.max(0, getPaddingEnd());
        int i21 = 1;
        if (iMax5 <= 0 && iMax6 <= 0) {
            iMax5 = Math.max(0, getPaddingLeft());
        } else if ((getContext().getApplicationInfo().flags & 4194304) != 0 && 1 == getLayoutDirection()) {
            iMax5 = iMax6;
        }
        int i22 = size - paddingWidth;
        int i23 = size2 - i20;
        int i24 = fVar4.f3370e;
        int i25 = fVar4.f3369d;
        int childCount = getChildCount();
        if (mode == Integer.MIN_VALUE) {
            if (childCount == 0) {
                iMax = Math.max(0, this.f1122d);
                iMin = iMax;
            } else {
                iMin = i22;
            }
            i21 = 2;
        } else if (mode == 0) {
            if (childCount == 0) {
                iMax = Math.max(0, this.f1122d);
                iMin = iMax;
            } else {
                iMin = 0;
            }
            i21 = 2;
        } else if (mode != 1073741824) {
            iMin = 0;
        } else {
            iMin = Math.min(this.f - i25, i22);
            i21 = 1;
        }
        if (mode2 == Integer.MIN_VALUE) {
            if (childCount == 0) {
                iMax2 = Math.max(0, this.f1123e);
                iMin2 = iMax2;
            } else {
                iMin2 = i23;
            }
            i5 = 2;
        } else if (mode2 != 0) {
            iMin2 = mode2 != 1073741824 ? 0 : Math.min(this.g - i24, i23);
            i5 = 1;
        } else {
            if (childCount == 0) {
                iMax2 = Math.max(0, this.f1123e);
                iMin2 = iMax2;
            } else {
                iMin2 = 0;
            }
            i5 = 2;
        }
        int iL = eVar.l();
        p034u.e eVar4 = eVar3.f3111f0;
        int i26 = iMin;
        if (i26 != iL || iMin2 != eVar.i()) {
            eVar4.f3211c = true;
        }
        eVar3.f3070N = 0;
        eVar3.f3071O = 0;
        int i27 = this.f - i25;
        int[] iArr2 = eVar3.f3103u;
        iArr2[0] = i27;
        iArr2[1] = this.g - i24;
        eVar3.f3073Q = 0;
        eVar3.f3074R = 0;
        eVar3.w(i21);
        eVar3.y(i26);
        eVar3.x(i5);
        eVar3.v(iMin2);
        int i28 = this.f1122d - i25;
        if (i28 < 0) {
            eVar3.f3073Q = 0;
        } else {
            eVar3.f3073Q = i28;
        }
        int i29 = this.f1123e - i24;
        if (i29 < 0) {
            eVar3.f3074R = 0;
        } else {
            eVar3.f3074R = i29;
        }
        eVar3.f3114j0 = iMax5;
        eVar3.f3115k0 = iMax3;
        C0018j c0018j4 = eVar3.f3110e0;
        c0018j4.getClass();
        f fVar5 = eVar3.g0;
        int size3 = eVar3.f3109d0.size();
        int iL2 = eVar.l();
        int i30 = eVar.i();
        boolean z6 = (i2 & 128) == 128;
        boolean z7 = z6 || (i2 & 64) == 64;
        if (z7) {
            int i31 = 0;
            while (true) {
                if (i31 < size3) {
                    d dVar = (d) eVar3.f3109d0.get(i31);
                    int[] iArr3 = dVar.f3087c0;
                    boolean z8 = (iArr3[0] == 3) && (iArr3[1] == 3) && dVar.f3068L > 0.0f;
                    if ((dVar.q() && z8) || ((dVar.r() && z8) || (dVar instanceof p032t.g) || dVar.q() || dVar.r())) {
                        i6 = 1073741824;
                        z7 = false;
                    } else {
                        i31++;
                    }
                } else {
                    i6 = 1073741824;
                }
            }
        } else {
            i6 = 1073741824;
        }
        if (((mode == i6 && mode2 == i6) || z6) && z7) {
            int iMin3 = Math.min(iArr2[0], i22);
            int iMin4 = Math.min(iArr2[1], i23);
            if (mode == 1073741824 && eVar.l() != iMin3) {
                eVar3.y(iMin3);
                eVar3.f3111f0.b = true;
            }
            if (mode2 == 1073741824 && eVar.i() != iMin4) {
                eVar3.v(iMin4);
                eVar3.f3111f0.b = true;
            }
            if (mode == 1073741824 && mode2 == 1073741824) {
                boolean z9 = eVar4.b;
                e eVar5 = eVar4.f3210a;
                if (z9 || eVar4.f3211c) {
                    for (d dVar2 : eVar5.f3109d0) {
                        dVar2.f3083a = false;
                        dVar2.f3088d.n();
                        dVar2.f3089e.m();
                    }
                    i16 = 0;
                    eVar5.f3083a = false;
                    eVar5.f3088d.n();
                    eVar5.f3089e.m();
                    eVar4.f3211c = false;
                } else {
                    i16 = 0;
                }
                eVar4.b(eVar4.f3212d);
                eVar5.f3070N = i16;
                eVar5.f3071O = i16;
                int iH = eVar5.h(i16);
                int iH2 = eVar5.h(1);
                if (eVar4.b) {
                    eVar4.c();
                }
                int iM = eVar5.m();
                int iN = eVar5.n();
                j jVar = eVar5.f3088d;
                fVar = fVar5;
                jVar.f3233h.d(iM);
                p034u.l lVar = eVar5.f3089e;
                i8 = iL2;
                lVar.f3233h.d(iN);
                eVar4.g();
                ArrayList<p034u.m> arrayList2 = eVar4.f3213e;
                i9 = i30;
                p034u.g gVar = jVar.f3232e;
                c0018j = c0018j4;
                p034u.g gVar2 = lVar.f3232e;
                i7 = size3;
                if (iH == 2 || iH2 == 2) {
                    if (z6) {
                        Iterator it2 = arrayList2.iterator();
                        while (it2.hasNext()) {
                            if (!((p034u.m) it2.next()).k()) {
                                z6 = false;
                                break;
                            }
                        }
                    }
                    if (z6 && iH == 2) {
                        eVar5.w(1);
                        eVar5.y(eVar4.d(eVar5, 0));
                        gVar.d(eVar5.l());
                    }
                    if (z6 && iH2 == 2) {
                        i17 = 1;
                        eVar5.x(1);
                        eVar5.v(eVar4.d(eVar5, 1));
                        gVar2.d(eVar5.i());
                    }
                    iArr = eVar5.f3087c0;
                    i18 = iArr[0];
                    if (i18 != i17 || i18 == 4) {
                        int iL3 = eVar5.l() + iM;
                        jVar.f3234i.d(iL3);
                        gVar.d(iL3 - iM);
                        eVar4.g();
                        i19 = iArr[1];
                        if (i19 != 1 || i19 == 4) {
                            int i32 = eVar5.i() + iN;
                            lVar.f3234i.d(i32);
                            gVar2.d(i32 - iN);
                        }
                        eVar4.g();
                        z4 = true;
                    } else {
                        z4 = false;
                    }
                    for (p034u.m mVar2 : arrayList2) {
                        if (mVar2.b == eVar5 || mVar2.g) {
                            mVar2.e();
                        }
                    }
                    it = arrayList2.iterator();
                    while (true) {
                        if (it.hasNext()) {
                            z5 = true;
                            break;
                        }
                        mVar = (p034u.m) it.next();
                        if (!z4 || mVar.b != eVar5) {
                            if (mVar.f3233h.f3221j || ((!mVar.f3234i.f3221j && !(mVar instanceof h)) || (!mVar.f3232e.f3221j && !(mVar instanceof p034u.c) && !(mVar instanceof h)))) {
                                z5 = false;
                                break;
                            }
                        }
                    }
                    eVar5.w(iH);
                    eVar5.x(iH2);
                    eVar3 = eVar;
                    zD = z5;
                    i13 = mode2;
                    i15 = 1073741824;
                    i10 = 2;
                } else {
                    mode2 = mode2;
                }
                i17 = 1;
                iArr = eVar5.f3087c0;
                i18 = iArr[0];
                if (i18 != i17) {
                    int iL4 = eVar5.l() + iM;
                    jVar.f3234i.d(iL4);
                    gVar.d(iL4 - iM);
                    eVar4.g();
                    i19 = iArr[1];
                    if (i19 != 1) {
                        int i33 = eVar5.i() + iN;
                        lVar.f3234i.d(i33);
                        gVar2.d(i33 - iN);
                    } else {
                        int i34 = eVar5.i() + iN;
                        lVar.f3234i.d(i34);
                        gVar2.d(i34 - iN);
                    }
                    eVar4.g();
                    z4 = true;
                } else {
                    int iL5 = eVar5.l() + iM;
                    jVar.f3234i.d(iL5);
                    gVar.d(iL5 - iM);
                    eVar4.g();
                    i19 = iArr[1];
                    if (i19 != 1) {
                        int i35 = eVar5.i() + iN;
                        lVar.f3234i.d(i35);
                        gVar2.d(i35 - iN);
                    } else {
                        int i36 = eVar5.i() + iN;
                        lVar.f3234i.d(i36);
                        gVar2.d(i36 - iN);
                    }
                    eVar4.g();
                    z4 = true;
                }
                while (r1.hasNext()) {
                    if (mVar2.b == eVar5) {
                    }
                    mVar2.e();
                }
                it = arrayList2.iterator();
                while (true) {
                    if (it.hasNext()) {
                        z5 = true;
                        break;
                    }
                    mVar = (p034u.m) it.next();
                    if (!z4) {
                    }
                    if (mVar.f3233h.f3221j) {
                    }
                    z5 = false;
                    break;
                }
                eVar5.w(iH);
                eVar5.x(iH2);
                eVar3 = eVar;
                zD = z5;
                i13 = mode2;
                i15 = 1073741824;
                i10 = 2;
            } else {
                c0018j = c0018j4;
                i13 = mode2;
                fVar = fVar5;
                i7 = size3;
                i8 = iL2;
                i9 = i30;
                boolean z10 = eVar4.b;
                e eVar6 = eVar4.f3210a;
                if (z10) {
                    for (d dVar3 : eVar6.f3109d0) {
                        dVar3.f3083a = false;
                        j jVar2 = dVar3.f3088d;
                        jVar2.f3232e.f3221j = false;
                        jVar2.g = false;
                        jVar2.n();
                        p034u.l lVar2 = dVar3.f3089e;
                        lVar2.f3232e.f3221j = false;
                        lVar2.g = false;
                        lVar2.m();
                    }
                    i14 = 0;
                    eVar6.f3083a = false;
                    j jVar3 = eVar6.f3088d;
                    jVar3.f3232e.f3221j = false;
                    jVar3.g = false;
                    jVar3.n();
                    p034u.l lVar3 = eVar6.f3089e;
                    lVar3.f3232e.f3221j = false;
                    lVar3.g = false;
                    lVar3.m();
                    eVar4.c();
                } else {
                    i14 = 0;
                }
                eVar4.b(eVar4.f3212d);
                eVar6.f3070N = i14;
                eVar6.f3071O = i14;
                eVar6.f3088d.f3233h.d(i14);
                eVar6.f3089e.f3233h.d(i14);
                i15 = 1073741824;
                eVar3 = eVar;
                if (mode == 1073741824) {
                    zD = eVar3.D(i14, z6);
                    i10 = 1;
                } else {
                    i10 = 0;
                    zD = true;
                }
                if (i13 == 1073741824) {
                    zD &= eVar3.D(1, z6);
                    i10++;
                }
            }
            if (zD) {
                eVar3.z(mode == i15, i13 == i15);
            }
        } else {
            c0018j = c0018j4;
            fVar = fVar5;
            i7 = size3;
            i8 = iL2;
            i9 = i30;
            i10 = 0;
            zD = false;
        }
        if (zD && i10 == 2) {
            return;
        }
        if (i7 > 0) {
            int size4 = eVar3.f3109d0.size();
            f fVar6 = eVar3.g0;
            int i37 = 0;
            while (i37 < size4) {
                d dVar4 = (d) eVar3.f3109d0.get(i37);
                if ((dVar4 instanceof p032t.h) || (dVar4.f3088d.f3232e.f3221j && dVar4.f3089e.f3232e.f3221j)) {
                    c0018j3 = c0018j;
                } else {
                    int iH3 = dVar4.h(0);
                    int iH4 = dVar4.h(1);
                    if (iH3 != 3 || dVar4.f3092j == 1 || iH4 != 3 || dVar4.f3093k == 1) {
                        c0018j3 = c0018j;
                        c0018j3.p(fVar6, dVar4, false);
                    } else {
                        c0018j3 = c0018j;
                    }
                }
                i37++;
                c0018j = c0018j3;
            }
            c0018j2 = c0018j;
            ConstraintLayout constraintLayout = fVar6.f3367a;
            int childCount2 = constraintLayout.getChildCount();
            for (int i38 = 0; i38 < childCount2; i38++) {
                constraintLayout.getChildAt(i38);
            }
            ArrayList arrayList3 = constraintLayout.b;
            int size5 = arrayList3.size();
            if (size5 > 0) {
                for (int i39 = 0; i39 < size5; i39++) {
                    ((c) arrayList3.get(i39)).getClass();
                }
            }
        } else {
            c0018j2 = c0018j;
        }
        int i40 = eVar3.f3120p0;
        ArrayList arrayList4 = (ArrayList) c0018j2.b;
        int size6 = arrayList4.size();
        int i41 = i8;
        int i42 = i9;
        if (i7 > 0) {
            c0018j2.t(eVar3, i41, i42);
        }
        if (size6 > 0) {
            int[] iArr4 = eVar3.f3087c0;
            boolean z11 = iArr4[0] == 2;
            boolean z12 = iArr4[1] == 2;
            int iL6 = eVar.l();
            e eVar7 = (e) c0018j2.f461d;
            int iMax7 = Math.max(iL6, eVar7.f3073Q);
            int iMax8 = Math.max(eVar.i(), eVar7.f3074R);
            int i43 = 0;
            boolean zP = false;
            while (i43 < size6) {
                d dVar5 = (d) arrayList4.get(i43);
                if (dVar5 instanceof p032t.g) {
                    int iL7 = dVar5.l();
                    int i44 = dVar5.i();
                    fVar3 = fVar;
                    boolean zP2 = zP | c0018j2.p(fVar3, dVar5, true);
                    int iL8 = dVar5.l();
                    int i45 = dVar5.i();
                    if (iL8 != iL7) {
                        dVar5.y(iL8);
                        if (z11 && dVar5.m() + dVar5.f3066J > iMax7) {
                            iMax7 = Math.max(iMax7, dVar5.g(4).c() + dVar5.m() + dVar5.f3066J);
                        }
                        z3 = true;
                    } else {
                        z3 = zP2;
                    }
                    if (i45 != i44) {
                        dVar5.v(i45);
                        if (z12 && dVar5.n() + dVar5.f3067K > iMax8) {
                            iMax8 = Math.max(iMax8, dVar5.g(5).c() + dVar5.n() + dVar5.f3067K);
                        }
                        z3 = true;
                    }
                    zP = ((p032t.g) dVar5).f3157l0 | z3;
                } else {
                    fVar3 = fVar;
                }
                i43++;
                fVar = fVar3;
                i40 = i40;
            }
            i11 = i40;
            f fVar7 = fVar;
            int i46 = 0;
            for (int i47 = 2; i46 < i47; i47 = 2) {
                int i48 = 0;
                while (i48 < size6) {
                    d dVar6 = (d) arrayList4.get(i48);
                    if (((dVar6 instanceof p032t.i) && !(dVar6 instanceof p032t.g)) || (dVar6 instanceof p032t.h) || dVar6.f3078V == 8 || ((dVar6.f3088d.f3232e.f3221j && dVar6.f3089e.f3232e.f3221j) || (dVar6 instanceof p032t.g))) {
                        fVar2 = fVar7;
                        arrayList = arrayList4;
                        i12 = size6;
                    } else {
                        int iL9 = dVar6.l();
                        int i49 = dVar6.i();
                        arrayList = arrayList4;
                        int i50 = dVar6.f3072P;
                        i12 = size6;
                        zP |= c0018j2.p(fVar7, dVar6, true);
                        int iL10 = dVar6.l();
                        fVar2 = fVar7;
                        int i51 = dVar6.i();
                        if (iL10 != iL9) {
                            dVar6.y(iL10);
                            if (z11 && dVar6.m() + dVar6.f3066J > iMax7) {
                                iMax7 = Math.max(iMax7, dVar6.g(4).c() + dVar6.m() + dVar6.f3066J);
                            }
                            zP = true;
                        }
                        if (i51 != i49) {
                            dVar6.v(i51);
                            if (z12 && dVar6.n() + dVar6.f3067K > iMax8) {
                                iMax8 = Math.max(iMax8, dVar6.g(5).c() + dVar6.n() + dVar6.f3067K);
                            }
                            zP = true;
                        }
                        if (dVar6.f3105w && i50 != dVar6.f3072P) {
                            zP = true;
                        }
                    }
                    i48++;
                    arrayList4 = arrayList;
                    size6 = i12;
                    fVar7 = fVar2;
                }
                f fVar8 = fVar7;
                ArrayList arrayList5 = arrayList4;
                int i52 = size6;
                if (zP) {
                    c0018j2.t(eVar, i41, i42);
                    zP = false;
                }
                i46++;
                fVar7 = fVar8;
                arrayList4 = arrayList5;
                size6 = i52;
            }
            eVar2 = eVar;
            if (zP) {
                c0018j2.t(eVar2, i41, i42);
                if (eVar.l() < iMax7) {
                    eVar2.y(iMax7);
                    z2 = true;
                } else {
                    z2 = false;
                }
                if (eVar.i() < iMax8) {
                    eVar2.v(iMax8);
                    z2 = true;
                }
                if (z2) {
                    c0018j2.t(eVar2, i41, i42);
                }
            }
        } else {
            i11 = i40;
            eVar2 = eVar3;
        }
        int i53 = i11;
        eVar2.f3120p0 = i53;
        p030s.e.f3001p = (i53 & 256) == 256;
    }

    @Override // android.view.View
    public final void forceLayout() {
        this.f1124h = true;
        super.forceLayout();
    }

    @Override // android.view.ViewGroup
    public final /* bridge */ /* synthetic */ ViewGroup.LayoutParams generateDefaultLayoutParams() {
        return a();
    }

    @Override // android.view.ViewGroup
    public final ViewGroup.LayoutParams generateLayoutParams(AttributeSet attributeSet) {
        int i2;
        Context context = getContext();
        p036v.e eVar = new p036v.e(context, attributeSet);
        eVar.f3334a = -1;
        eVar.b = -1;
        eVar.f3337c = -1.0f;
        eVar.f3339d = -1;
        eVar.f3341e = -1;
        eVar.f = -1;
        eVar.g = -1;
        eVar.f3344h = -1;
        eVar.f3346i = -1;
        eVar.f3348j = -1;
        eVar.f3350k = -1;
        eVar.f3352l = -1;
        eVar.f3353m = -1;
        eVar.f3354n = 0;
        eVar.f3355o = 0.0f;
        eVar.f3356p = -1;
        eVar.f3357q = -1;
        eVar.f3358r = -1;
        eVar.f3359s = -1;
        eVar.f3360t = -1;
        eVar.f3361u = -1;
        eVar.f3362v = -1;
        eVar.f3363w = -1;
        eVar.f3364x = -1;
        eVar.f3365y = -1;
        eVar.f3366z = 0.5f;
        eVar.f3309A = 0.5f;
        eVar.f3310B = null;
        eVar.f3311C = 1;
        eVar.f3312D = -1.0f;
        eVar.f3313E = -1.0f;
        eVar.F = 0;
        eVar.f3314G = 0;
        eVar.f3315H = 0;
        eVar.f3316I = 0;
        eVar.f3317J = 0;
        eVar.f3318K = 0;
        eVar.f3319L = 0;
        eVar.f3320M = 0;
        eVar.f3321N = 1.0f;
        eVar.f3322O = 1.0f;
        eVar.f3323P = -1;
        eVar.f3324Q = -1;
        eVar.f3325R = -1;
        eVar.f3326S = false;
        eVar.f3327T = false;
        eVar.f3328U = null;
        eVar.f3329V = true;
        eVar.f3330W = true;
        eVar.f3331X = false;
        eVar.f3332Y = false;
        eVar.f3333Z = false;
        eVar.f3335a0 = -1;
        eVar.f3336b0 = -1;
        eVar.f3338c0 = -1;
        eVar.f3340d0 = -1;
        eVar.f3342e0 = -1;
        eVar.f3343f0 = -1;
        eVar.g0 = 0.5f;
        eVar.f3351k0 = new d();
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, q.b);
        int indexCount = typedArrayObtainStyledAttributes.getIndexCount();
        for (int i3 = 0; i3 < indexCount; i3++) {
            int index = typedArrayObtainStyledAttributes.getIndex(i3);
            int i4 = p036v.d.f3308a.get(index);
            switch (i4) {
                case 1:
                    eVar.f3325R = typedArrayObtainStyledAttributes.getInt(index, eVar.f3325R);
                    break;
                case 2:
                    int resourceId = typedArrayObtainStyledAttributes.getResourceId(index, eVar.f3353m);
                    eVar.f3353m = resourceId;
                    if (resourceId == -1) {
                        eVar.f3353m = typedArrayObtainStyledAttributes.getInt(index, -1);
                    }
                    break;
                case 3:
                    eVar.f3354n = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, eVar.f3354n);
                    break;
                case 4:
                    float f = typedArrayObtainStyledAttributes.getFloat(index, eVar.f3355o) % 360.0f;
                    eVar.f3355o = f;
                    if (f < 0.0f) {
                        eVar.f3355o = (360.0f - f) % 360.0f;
                    }
                    break;
                case 5:
                    eVar.f3334a = typedArrayObtainStyledAttributes.getDimensionPixelOffset(index, eVar.f3334a);
                    break;
                case 6:
                    eVar.b = typedArrayObtainStyledAttributes.getDimensionPixelOffset(index, eVar.b);
                    break;
                case 7:
                    eVar.f3337c = typedArrayObtainStyledAttributes.getFloat(index, eVar.f3337c);
                    break;
                case 8:
                    int resourceId2 = typedArrayObtainStyledAttributes.getResourceId(index, eVar.f3339d);
                    eVar.f3339d = resourceId2;
                    if (resourceId2 == -1) {
                        eVar.f3339d = typedArrayObtainStyledAttributes.getInt(index, -1);
                    }
                    break;
                case 9:
                    int resourceId3 = typedArrayObtainStyledAttributes.getResourceId(index, eVar.f3341e);
                    eVar.f3341e = resourceId3;
                    if (resourceId3 == -1) {
                        eVar.f3341e = typedArrayObtainStyledAttributes.getInt(index, -1);
                    }
                    break;
                case 10:
                    int resourceId4 = typedArrayObtainStyledAttributes.getResourceId(index, eVar.f);
                    eVar.f = resourceId4;
                    if (resourceId4 == -1) {
                        eVar.f = typedArrayObtainStyledAttributes.getInt(index, -1);
                    }
                    break;
                case 11:
                    int resourceId5 = typedArrayObtainStyledAttributes.getResourceId(index, eVar.g);
                    eVar.g = resourceId5;
                    if (resourceId5 == -1) {
                        eVar.g = typedArrayObtainStyledAttributes.getInt(index, -1);
                    }
                    break;
                case 12:
                    int resourceId6 = typedArrayObtainStyledAttributes.getResourceId(index, eVar.f3344h);
                    eVar.f3344h = resourceId6;
                    if (resourceId6 == -1) {
                        eVar.f3344h = typedArrayObtainStyledAttributes.getInt(index, -1);
                    }
                    break;
                case 13:
                    int resourceId7 = typedArrayObtainStyledAttributes.getResourceId(index, eVar.f3346i);
                    eVar.f3346i = resourceId7;
                    if (resourceId7 == -1) {
                        eVar.f3346i = typedArrayObtainStyledAttributes.getInt(index, -1);
                    }
                    break;
                case 14:
                    int resourceId8 = typedArrayObtainStyledAttributes.getResourceId(index, eVar.f3348j);
                    eVar.f3348j = resourceId8;
                    if (resourceId8 == -1) {
                        eVar.f3348j = typedArrayObtainStyledAttributes.getInt(index, -1);
                    }
                    break;
                case 15:
                    int resourceId9 = typedArrayObtainStyledAttributes.getResourceId(index, eVar.f3350k);
                    eVar.f3350k = resourceId9;
                    if (resourceId9 == -1) {
                        eVar.f3350k = typedArrayObtainStyledAttributes.getInt(index, -1);
                    }
                    break;
                case 16:
                    int resourceId10 = typedArrayObtainStyledAttributes.getResourceId(index, eVar.f3352l);
                    eVar.f3352l = resourceId10;
                    if (resourceId10 == -1) {
                        eVar.f3352l = typedArrayObtainStyledAttributes.getInt(index, -1);
                    }
                    break;
                case 17:
                    int resourceId11 = typedArrayObtainStyledAttributes.getResourceId(index, eVar.f3356p);
                    eVar.f3356p = resourceId11;
                    if (resourceId11 == -1) {
                        eVar.f3356p = typedArrayObtainStyledAttributes.getInt(index, -1);
                    }
                    break;
                case 18:
                    int resourceId12 = typedArrayObtainStyledAttributes.getResourceId(index, eVar.f3357q);
                    eVar.f3357q = resourceId12;
                    if (resourceId12 == -1) {
                        eVar.f3357q = typedArrayObtainStyledAttributes.getInt(index, -1);
                    }
                    break;
                case 19:
                    int resourceId13 = typedArrayObtainStyledAttributes.getResourceId(index, eVar.f3358r);
                    eVar.f3358r = resourceId13;
                    if (resourceId13 == -1) {
                        eVar.f3358r = typedArrayObtainStyledAttributes.getInt(index, -1);
                    }
                    break;
                case 20:
                    int resourceId14 = typedArrayObtainStyledAttributes.getResourceId(index, eVar.f3359s);
                    eVar.f3359s = resourceId14;
                    if (resourceId14 == -1) {
                        eVar.f3359s = typedArrayObtainStyledAttributes.getInt(index, -1);
                    }
                    break;
                case 21:
                    eVar.f3360t = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, eVar.f3360t);
                    break;
                case 22:
                    eVar.f3361u = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, eVar.f3361u);
                    break;
                case 23:
                    eVar.f3362v = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, eVar.f3362v);
                    break;
                case 24:
                    eVar.f3363w = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, eVar.f3363w);
                    break;
                case 25:
                    eVar.f3364x = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, eVar.f3364x);
                    break;
                case 26:
                    eVar.f3365y = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, eVar.f3365y);
                    break;
                case 27:
                    eVar.f3326S = typedArrayObtainStyledAttributes.getBoolean(index, eVar.f3326S);
                    break;
                case 28:
                    eVar.f3327T = typedArrayObtainStyledAttributes.getBoolean(index, eVar.f3327T);
                    break;
                case 29:
                    eVar.f3366z = typedArrayObtainStyledAttributes.getFloat(index, eVar.f3366z);
                    break;
                case 30:
                    eVar.f3309A = typedArrayObtainStyledAttributes.getFloat(index, eVar.f3309A);
                    break;
                case 31:
                    int i5 = typedArrayObtainStyledAttributes.getInt(index, 0);
                    eVar.f3315H = i5;
                    if (i5 == 1) {
                        Log.e("ConstraintLayout", "layout_constraintWidth_default=\"wrap\" is deprecated.\nUse layout_width=\"WRAP_CONTENT\" and layout_constrainedWidth=\"true\" instead.");
                    }
                    break;
                case 32:
                    int i6 = typedArrayObtainStyledAttributes.getInt(index, 0);
                    eVar.f3316I = i6;
                    if (i6 == 1) {
                        Log.e("ConstraintLayout", "layout_constraintHeight_default=\"wrap\" is deprecated.\nUse layout_height=\"WRAP_CONTENT\" and layout_constrainedHeight=\"true\" instead.");
                    }
                    break;
                case 33:
                    try {
                        eVar.f3317J = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, eVar.f3317J);
                    } catch (Exception unused) {
                        if (typedArrayObtainStyledAttributes.getInt(index, eVar.f3317J) == -2) {
                            eVar.f3317J = -2;
                        }
                    }
                    break;
                case 34:
                    try {
                        eVar.f3319L = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, eVar.f3319L);
                    } catch (Exception unused2) {
                        if (typedArrayObtainStyledAttributes.getInt(index, eVar.f3319L) == -2) {
                            eVar.f3319L = -2;
                        }
                    }
                    break;
                case 35:
                    eVar.f3321N = Math.max(0.0f, typedArrayObtainStyledAttributes.getFloat(index, eVar.f3321N));
                    eVar.f3315H = 2;
                    break;
                case 36:
                    try {
                        eVar.f3318K = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, eVar.f3318K);
                    } catch (Exception unused3) {
                        if (typedArrayObtainStyledAttributes.getInt(index, eVar.f3318K) == -2) {
                            eVar.f3318K = -2;
                        }
                    }
                    break;
                case 37:
                    try {
                        eVar.f3320M = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, eVar.f3320M);
                    } catch (Exception unused4) {
                        if (typedArrayObtainStyledAttributes.getInt(index, eVar.f3320M) == -2) {
                            eVar.f3320M = -2;
                        }
                    }
                    break;
                case 38:
                    eVar.f3322O = Math.max(0.0f, typedArrayObtainStyledAttributes.getFloat(index, eVar.f3322O));
                    eVar.f3316I = 2;
                    break;
                default:
                    switch (i4) {
                        case 44:
                            String string = typedArrayObtainStyledAttributes.getString(index);
                            eVar.f3310B = string;
                            eVar.f3311C = -1;
                            if (string != null) {
                                int length = string.length();
                                int iIndexOf = eVar.f3310B.indexOf(44);
                                if (iIndexOf <= 0 || iIndexOf >= length - 1) {
                                    i2 = 0;
                                } else {
                                    String strSubstring = eVar.f3310B.substring(0, iIndexOf);
                                    if (strSubstring.equalsIgnoreCase("W")) {
                                        eVar.f3311C = 0;
                                    } else if (strSubstring.equalsIgnoreCase("H")) {
                                        eVar.f3311C = 1;
                                    }
                                    i2 = iIndexOf + 1;
                                }
                                int iIndexOf2 = eVar.f3310B.indexOf(58);
                                if (iIndexOf2 < 0 || iIndexOf2 >= length - 1) {
                                    String strSubstring2 = eVar.f3310B.substring(i2);
                                    if (strSubstring2.length() > 0) {
                                        Float.parseFloat(strSubstring2);
                                    }
                                } else {
                                    String strSubstring3 = eVar.f3310B.substring(i2, iIndexOf2);
                                    String strSubstring4 = eVar.f3310B.substring(iIndexOf2 + 1);
                                    if (strSubstring3.length() > 0 && strSubstring4.length() > 0) {
                                        try {
                                            float f2 = Float.parseFloat(strSubstring3);
                                            float f3 = Float.parseFloat(strSubstring4);
                                            if (f2 > 0.0f && f3 > 0.0f) {
                                                if (eVar.f3311C == 1) {
                                                    Math.abs(f3 / f2);
                                                } else {
                                                    Math.abs(f2 / f3);
                                                }
                                            }
                                        } catch (NumberFormatException unused5) {
                                        }
                                    }
                                }
                            }
                            break;
                        case 45:
                            eVar.f3312D = typedArrayObtainStyledAttributes.getFloat(index, eVar.f3312D);
                            break;
                        case 46:
                            eVar.f3313E = typedArrayObtainStyledAttributes.getFloat(index, eVar.f3313E);
                            break;
                        case 47:
                            eVar.F = typedArrayObtainStyledAttributes.getInt(index, 0);
                            break;
                        case 48:
                            eVar.f3314G = typedArrayObtainStyledAttributes.getInt(index, 0);
                            break;
                        case 49:
                            eVar.f3323P = typedArrayObtainStyledAttributes.getDimensionPixelOffset(index, eVar.f3323P);
                            break;
                        case 50:
                            eVar.f3324Q = typedArrayObtainStyledAttributes.getDimensionPixelOffset(index, eVar.f3324Q);
                            break;
                        case 51:
                            eVar.f3328U = typedArrayObtainStyledAttributes.getString(index);
                            break;
                    }
                    break;
            }
        }
        typedArrayObtainStyledAttributes.recycle();
        eVar.a();
        return eVar;
    }

    public int getMaxHeight() {
        return this.g;
    }

    public int getMaxWidth() {
        return this.f;
    }

    public int getMinHeight() {
        return this.f1123e;
    }

    public int getMinWidth() {
        return this.f1122d;
    }

    public int getOptimizationLevel() {
        return this.f1121c.f3120p0;
    }

    @Override // android.view.ViewGroup, android.view.View
    public void onLayout(boolean z2, int i2, int i3, int i4, int i5) {
        int childCount = getChildCount();
        boolean zIsInEditMode = isInEditMode();
        for (int i6 = 0; i6 < childCount; i6++) {
            View childAt = getChildAt(i6);
            p036v.e eVar = (p036v.e) childAt.getLayoutParams();
            d dVar = eVar.f3351k0;
            if (childAt.getVisibility() != 8 || eVar.f3332Y || eVar.f3333Z || zIsInEditMode) {
                int iM = dVar.m();
                int iN = dVar.n();
                childAt.layout(iM, iN, dVar.l() + iM, dVar.i() + iN);
            }
        }
        ArrayList arrayList = this.b;
        int size = arrayList.size();
        if (size > 0) {
            for (int i7 = 0; i7 < size; i7++) {
                ((c) arrayList.get(i7)).getClass();
            }
        }
    }

    /* JADX WARN: Code duplicated, block: B:150:0x02e1  */
    /* JADX WARN: Code duplicated, block: B:152:0x02eb  */
    /* JADX WARN: Code duplicated, block: B:153:0x02fd  */
    /* JADX WARN: Code duplicated, block: B:159:0x031e  */
    /* JADX WARN: Code duplicated, block: B:161:0x0328  */
    /* JADX WARN: Code duplicated, block: B:162:0x033b  */
    /* JADX WARN: Code duplicated, block: B:169:0x0362  */
    /* JADX WARN: Code duplicated, block: B:171:0x036c  */
    /* JADX WARN: Code duplicated, block: B:172:0x0380  */
    /* JADX WARN: Code duplicated, block: B:179:0x03a6  */
    /* JADX WARN: Code duplicated, block: B:187:0x03f4  */
    /* JADX WARN: Code duplicated, block: B:190:0x03fc  */
    /* JADX WARN: Code duplicated, block: B:264:0x0529  */
    /* JADX WARN: Code duplicated, block: B:90:0x0175  */
    /* JADX WARN: Code duplicated, block: B:98:0x01a4  */
    @Override // android.view.View
    public void onMeasure(int i2, int i3) {
        e eVar;
        boolean z2;
        int i4;
        int i5;
        e eVar2;
        d dVar;
        int i6;
        int i7;
        d dVar2;
        int i8;
        int i9;
        d dVar3;
        int i10;
        float f;
        View view;
        d dVar4;
        d dVar5;
        d dVar6;
        d dVar7;
        int i11;
        int i12;
        int i13;
        float fAbs;
        int i14;
        ArrayList arrayList;
        int i15;
        ArrayList arrayList2;
        View view2;
        p032t.i iVar;
        d dVarB;
        d dVar8;
        ConstraintLayout constraintLayout = this;
        int i16 = 0;
        boolean z3 = (getContext().getApplicationInfo().flags & 4194304) != 0 && 1 == getLayoutDirection();
        e eVar3 = constraintLayout.f1121c;
        eVar3.f3112h0 = z3;
        if (constraintLayout.f1124h) {
            constraintLayout.f1124h = false;
            int childCount = getChildCount();
            int i17 = 0;
            while (true) {
                if (i17 >= childCount) {
                    z2 = false;
                    break;
                } else {
                    if (constraintLayout.getChildAt(i17).isLayoutRequested()) {
                        z2 = true;
                        break;
                    }
                    i17++;
                }
            }
            if (z2) {
                boolean zIsInEditMode = isInEditMode();
                int childCount2 = getChildCount();
                for (int i18 = 0; i18 < childCount2; i18++) {
                    d dVarB2 = constraintLayout.b(constraintLayout.getChildAt(i18));
                    if (dVarB2 != null) {
                        dVarB2.s();
                    }
                }
                SparseArray sparseArray = constraintLayout.f1120a;
                if (zIsInEditMode) {
                    for (int i19 = 0; i19 < childCount2; i19++) {
                        View childAt = constraintLayout.getChildAt(i19);
                        try {
                            String resourceName = getResources().getResourceName(childAt.getId());
                            Integer numValueOf = Integer.valueOf(childAt.getId());
                            if (resourceName != null) {
                                if (constraintLayout.f1129m == null) {
                                    constraintLayout.f1129m = new HashMap();
                                }
                                int iIndexOf = resourceName.indexOf("/");
                                constraintLayout.f1129m.put(iIndexOf != -1 ? resourceName.substring(iIndexOf + 1) : resourceName, numValueOf);
                            }
                            int iIndexOf2 = resourceName.indexOf(47);
                            if (iIndexOf2 != -1) {
                                resourceName = resourceName.substring(iIndexOf2 + 1);
                            }
                            int id = childAt.getId();
                            if (id != 0) {
                                View viewFindViewById = (View) sparseArray.get(id);
                                if (viewFindViewById == null && (viewFindViewById = constraintLayout.findViewById(id)) != null && viewFindViewById != constraintLayout && viewFindViewById.getParent() == constraintLayout) {
                                    constraintLayout.onViewAdded(viewFindViewById);
                                }
                                dVar8 = viewFindViewById == constraintLayout ? eVar3 : viewFindViewById == null ? null : ((p036v.e) viewFindViewById.getLayoutParams()).f3351k0;
                            }
                            dVar8.f3079W = resourceName;
                        } catch (Resources.NotFoundException unused) {
                        }
                    }
                }
                if (constraintLayout.f1128l != -1) {
                    for (int i20 = 0; i20 < childCount2; i20++) {
                        constraintLayout.getChildAt(i20).getId();
                    }
                }
                m mVar = constraintLayout.f1126j;
                if (mVar != null) {
                    mVar.a(constraintLayout);
                }
                eVar3.f3109d0.clear();
                ArrayList arrayList3 = constraintLayout.b;
                int size = arrayList3.size();
                if (size > 0) {
                    int i21 = 0;
                    while (i21 < size) {
                        c cVar = (c) arrayList3.get(i21);
                        if (cVar.isInEditMode()) {
                            cVar.setIds(cVar.f3307e);
                        }
                        p032t.i iVar2 = cVar.f3306d;
                        if (iVar2 == null) {
                            arrayList = arrayList3;
                            i15 = size;
                        } else {
                            iVar2.f3176e0 = i16;
                            Arrays.fill(iVar2.f3175d0, (Object) null);
                            int i22 = i16;
                            while (i22 < cVar.b) {
                                int i23 = cVar.f3304a[i22];
                                View view3 = (View) constraintLayout.f1120a.get(i23);
                                if (view3 == null) {
                                    Integer numValueOf2 = Integer.valueOf(i23);
                                    HashMap map = cVar.f;
                                    String str = (String) map.get(numValueOf2);
                                    int iD = cVar.d(constraintLayout, str);
                                    arrayList2 = arrayList3;
                                    if (iD != 0) {
                                        cVar.f3304a[i22] = iD;
                                        map.put(Integer.valueOf(iD), str);
                                        view2 = (View) constraintLayout.f1120a.get(iD);
                                    }
                                    if (view2 != null) {
                                        iVar = cVar.f3306d;
                                        dVarB = constraintLayout.b(view2);
                                        iVar.getClass();
                                        if (dVarB == iVar && dVarB != null) {
                                            int i24 = iVar.f3176e0 + 1;
                                            d[] dVarArr = iVar.f3175d0;
                                            if (i24 > dVarArr.length) {
                                                iVar.f3175d0 = (d[]) Arrays.copyOf(dVarArr, dVarArr.length * 2);
                                            }
                                            d[] dVarArr2 = iVar.f3175d0;
                                            int i25 = iVar.f3176e0;
                                            dVarArr2[i25] = dVarB;
                                            iVar.f3176e0 = i25 + 1;
                                        }
                                    }
                                    i22++;
                                    size = size;
                                    arrayList3 = arrayList2;
                                } else {
                                    arrayList2 = arrayList3;
                                }
                                view2 = view3;
                                if (view2 != null) {
                                    iVar = cVar.f3306d;
                                    dVarB = constraintLayout.b(view2);
                                    iVar.getClass();
                                    if (dVarB == iVar) {
                                    }
                                }
                                i22++;
                                size = size;
                                arrayList3 = arrayList2;
                            }
                            arrayList = arrayList3;
                            i15 = size;
                            cVar.f3306d.B();
                        }
                        i21++;
                        size = i15;
                        arrayList3 = arrayList;
                        i16 = 0;
                    }
                }
                for (int i26 = 0; i26 < childCount2; i26++) {
                    constraintLayout.getChildAt(i26);
                }
                SparseArray sparseArray2 = constraintLayout.f1130n;
                sparseArray2.clear();
                sparseArray2.put(0, eVar3);
                sparseArray2.put(getId(), eVar3);
                for (int i27 = 0; i27 < childCount2; i27++) {
                    View childAt2 = constraintLayout.getChildAt(i27);
                    sparseArray2.put(childAt2.getId(), constraintLayout.b(childAt2));
                }
                int i28 = 0;
                while (i28 < childCount2) {
                    View childAt3 = constraintLayout.getChildAt(i28);
                    d dVarB3 = constraintLayout.b(childAt3);
                    if (dVarB3 == null) {
                        eVar2 = eVar3;
                        i5 = childCount2;
                    } else {
                        p036v.e eVar4 = (p036v.e) childAt3.getLayoutParams();
                        eVar3.f3109d0.add(dVarB3);
                        d dVar9 = dVarB3.f3065I;
                        if (dVar9 != null) {
                            ((e) dVar9).f3109d0.remove(dVarB3);
                            dVarB3.f3065I = null;
                        }
                        dVarB3.f3065I = eVar3;
                        eVar4.a();
                        dVarB3.f3078V = childAt3.getVisibility();
                        dVarB3.f3077U = childAt3;
                        if (childAt3 instanceof c) {
                            ((c) childAt3).f(dVarB3, eVar3.f3112h0);
                        }
                        if (eVar4.f3332Y) {
                            p032t.h hVar = (p032t.h) dVarB3;
                            int i29 = eVar4.f3345h0;
                            int i30 = eVar4.f3347i0;
                            float f2 = eVar4.f3349j0;
                            if (f2 != -1.0f) {
                                if (f2 > -1.0f) {
                                    hVar.f3171d0 = f2;
                                    hVar.f3172e0 = -1;
                                    hVar.f3173f0 = -1;
                                }
                            } else if (i29 != -1) {
                                if (i29 > -1) {
                                    hVar.f3171d0 = -1.0f;
                                    hVar.f3172e0 = i29;
                                    hVar.f3173f0 = -1;
                                }
                            } else if (i30 != -1 && i30 > -1) {
                                hVar.f3171d0 = -1.0f;
                                hVar.f3172e0 = -1;
                                hVar.f3173f0 = i30;
                            }
                            eVar2 = eVar3;
                            i5 = childCount2;
                        } else {
                            int i31 = eVar4.f3335a0;
                            int i32 = eVar4.f3336b0;
                            int i33 = eVar4.f3338c0;
                            int i34 = eVar4.f3340d0;
                            i5 = childCount2;
                            int i35 = eVar4.f3342e0;
                            int i36 = eVar4.f3343f0;
                            float f3 = eVar4.g0;
                            int i37 = eVar4.f3353m;
                            eVar2 = eVar3;
                            if (i37 != -1) {
                                d dVar10 = (d) sparseArray2.get(i37);
                                if (dVar10 != null) {
                                    float f4 = eVar4.f3355o;
                                    dVarB3.o(7, 7, eVar4.f3354n, 0, dVar10);
                                    dVarB3.f3104v = f4;
                                }
                            } else {
                                int i38 = -1;
                                if (i31 != -1) {
                                    d dVar11 = (d) sparseArray2.get(i31);
                                    if (dVar11 != null) {
                                        dVarB3.o(2, 2, ((ViewGroup.MarginLayoutParams) eVar4).leftMargin, i35, dVar11);
                                    }
                                } else if (i32 == -1) {
                                    if (i33 != i38) {
                                        dVar7 = (d) sparseArray2.get(i33);
                                        if (dVar7 != null) {
                                            dVarB3.o(4, 2, ((ViewGroup.MarginLayoutParams) eVar4).rightMargin, i36, dVar7);
                                        }
                                    } else if (i34 != i38 && (dVar = (d) sparseArray2.get(i34)) != null) {
                                        dVarB3.o(4, 4, ((ViewGroup.MarginLayoutParams) eVar4).rightMargin, i36, dVar);
                                    }
                                    i6 = eVar4.f3344h;
                                    if (i6 != -1) {
                                        dVar6 = (d) sparseArray2.get(i6);
                                        if (dVar6 != null) {
                                            dVarB3.o(3, 3, ((ViewGroup.MarginLayoutParams) eVar4).topMargin, eVar4.f3361u, dVar6);
                                        }
                                    } else {
                                        i7 = eVar4.f3346i;
                                        if (i7 != -1 && (dVar2 = (d) sparseArray2.get(i7)) != null) {
                                            dVarB3.o(3, 5, ((ViewGroup.MarginLayoutParams) eVar4).topMargin, eVar4.f3361u, dVar2);
                                        }
                                    }
                                    i8 = eVar4.f3348j;
                                    if (i8 != -1) {
                                        dVar5 = (d) sparseArray2.get(i8);
                                        if (dVar5 != null) {
                                            dVarB3.o(5, 3, ((ViewGroup.MarginLayoutParams) eVar4).bottomMargin, eVar4.f3363w, dVar5);
                                        }
                                    } else {
                                        i9 = eVar4.f3350k;
                                        if (i9 != -1 && (dVar3 = (d) sparseArray2.get(i9)) != null) {
                                            dVarB3.o(5, 5, ((ViewGroup.MarginLayoutParams) eVar4).bottomMargin, eVar4.f3363w, dVar3);
                                        }
                                    }
                                    i10 = eVar4.f3352l;
                                    if (i10 != -1) {
                                        view = (View) sparseArray.get(i10);
                                        dVar4 = (d) sparseArray2.get(eVar4.f3352l);
                                        if (dVar4 != null && view != null && (view.getLayoutParams() instanceof p036v.e)) {
                                            p036v.e eVar5 = (p036v.e) view.getLayoutParams();
                                            eVar4.f3331X = true;
                                            eVar5.f3331X = true;
                                            dVarB3.g(6).b(dVar4.g(6), 0, -1, true);
                                            dVarB3.f3105w = true;
                                            eVar5.f3351k0.f3105w = true;
                                            dVarB3.g(3).h();
                                            dVarB3.g(5).h();
                                        }
                                    }
                                    if (f3 >= 0.0f) {
                                        dVarB3.f3075S = f3;
                                    }
                                    f = eVar4.f3309A;
                                    if (f >= 0.0f) {
                                        dVarB3.f3076T = f;
                                    }
                                } else {
                                    d dVar12 = (d) sparseArray2.get(i32);
                                    if (dVar12 != null) {
                                        dVarB3.o(2, 4, ((ViewGroup.MarginLayoutParams) eVar4).leftMargin, i35, dVar12);
                                    }
                                }
                                i38 = -1;
                                if (i33 != i38) {
                                    dVar7 = (d) sparseArray2.get(i33);
                                    if (dVar7 != null) {
                                        dVarB3.o(4, 2, ((ViewGroup.MarginLayoutParams) eVar4).rightMargin, i36, dVar7);
                                    }
                                } else if (i34 != i38) {
                                    dVarB3.o(4, 4, ((ViewGroup.MarginLayoutParams) eVar4).rightMargin, i36, dVar);
                                }
                                i6 = eVar4.f3344h;
                                if (i6 != -1) {
                                    dVar6 = (d) sparseArray2.get(i6);
                                    if (dVar6 != null) {
                                        dVarB3.o(3, 3, ((ViewGroup.MarginLayoutParams) eVar4).topMargin, eVar4.f3361u, dVar6);
                                    }
                                } else {
                                    i7 = eVar4.f3346i;
                                    if (i7 != -1) {
                                        dVarB3.o(3, 5, ((ViewGroup.MarginLayoutParams) eVar4).topMargin, eVar4.f3361u, dVar2);
                                    }
                                }
                                i8 = eVar4.f3348j;
                                if (i8 != -1) {
                                    dVar5 = (d) sparseArray2.get(i8);
                                    if (dVar5 != null) {
                                        dVarB3.o(5, 3, ((ViewGroup.MarginLayoutParams) eVar4).bottomMargin, eVar4.f3363w, dVar5);
                                    }
                                } else {
                                    i9 = eVar4.f3350k;
                                    if (i9 != -1) {
                                        dVarB3.o(5, 5, ((ViewGroup.MarginLayoutParams) eVar4).bottomMargin, eVar4.f3363w, dVar3);
                                    }
                                }
                                i10 = eVar4.f3352l;
                                if (i10 != -1) {
                                    view = (View) sparseArray.get(i10);
                                    dVar4 = (d) sparseArray2.get(eVar4.f3352l);
                                    if (dVar4 != null) {
                                        p036v.e eVar6 = (p036v.e) view.getLayoutParams();
                                        eVar4.f3331X = true;
                                        eVar6.f3331X = true;
                                        dVarB3.g(6).b(dVar4.g(6), 0, -1, true);
                                        dVarB3.f3105w = true;
                                        eVar6.f3351k0.f3105w = true;
                                        dVarB3.g(3).h();
                                        dVarB3.g(5).h();
                                    }
                                }
                                if (f3 >= 0.0f) {
                                    dVarB3.f3075S = f3;
                                }
                                f = eVar4.f3309A;
                                if (f >= 0.0f) {
                                    dVarB3.f3076T = f;
                                }
                            }
                            if (zIsInEditMode && ((i14 = eVar4.f3323P) != -1 || eVar4.f3324Q != -1)) {
                                int i39 = eVar4.f3324Q;
                                dVarB3.f3070N = i14;
                                dVarB3.f3071O = i39;
                            }
                            if (eVar4.f3329V) {
                                dVarB3.w(1);
                                dVarB3.y(((ViewGroup.MarginLayoutParams) eVar4).width);
                                if (((ViewGroup.MarginLayoutParams) eVar4).width == -2) {
                                    dVarB3.w(2);
                                }
                            } else if (((ViewGroup.MarginLayoutParams) eVar4).width == -1) {
                                if (eVar4.f3326S) {
                                    dVarB3.w(3);
                                } else {
                                    dVarB3.w(4);
                                }
                                dVarB3.g(2).f3057e = ((ViewGroup.MarginLayoutParams) eVar4).leftMargin;
                                dVarB3.g(4).f3057e = ((ViewGroup.MarginLayoutParams) eVar4).rightMargin;
                            } else {
                                dVarB3.w(3);
                                dVarB3.y(0);
                            }
                            if (eVar4.f3330W) {
                                i11 = -1;
                                dVarB3.x(1);
                                dVarB3.v(((ViewGroup.MarginLayoutParams) eVar4).height);
                                if (((ViewGroup.MarginLayoutParams) eVar4).height == -2) {
                                    dVarB3.x(2);
                                }
                            } else {
                                i11 = -1;
                                if (((ViewGroup.MarginLayoutParams) eVar4).height == -1) {
                                    if (eVar4.f3327T) {
                                        dVarB3.x(3);
                                    } else {
                                        dVarB3.x(4);
                                    }
                                    dVarB3.g(3).f3057e = ((ViewGroup.MarginLayoutParams) eVar4).topMargin;
                                    dVarB3.g(5).f3057e = ((ViewGroup.MarginLayoutParams) eVar4).bottomMargin;
                                } else {
                                    dVarB3.x(3);
                                    dVarB3.v(0);
                                }
                            }
                            String str2 = eVar4.f3310B;
                            if (str2 == null || str2.length() == 0) {
                                dVarB3.f3068L = 0.0f;
                            } else {
                                int length = str2.length();
                                int iIndexOf3 = str2.indexOf(44);
                                if (iIndexOf3 <= 0 || iIndexOf3 >= length - 1) {
                                    i12 = i11;
                                    i13 = 0;
                                } else {
                                    String strSubstring = str2.substring(0, iIndexOf3);
                                    i12 = strSubstring.equalsIgnoreCase("W") ? 0 : strSubstring.equalsIgnoreCase("H") ? 1 : i11;
                                    i13 = iIndexOf3 + 1;
                                }
                                int iIndexOf4 = str2.indexOf(58);
                                if (iIndexOf4 < 0 || iIndexOf4 >= length - 1) {
                                    String strSubstring2 = str2.substring(i13);
                                    if (strSubstring2.length() > 0) {
                                        fAbs = Float.parseFloat(strSubstring2);
                                    } else {
                                        fAbs = 0.0f;
                                    }
                                } else {
                                    String strSubstring3 = str2.substring(i13, iIndexOf4);
                                    String strSubstring4 = str2.substring(iIndexOf4 + 1);
                                    if (strSubstring3.length() <= 0 || strSubstring4.length() <= 0) {
                                        fAbs = 0.0f;
                                    } else {
                                        try {
                                            float f5 = Float.parseFloat(strSubstring3);
                                            float f6 = Float.parseFloat(strSubstring4);
                                            if (f5 <= 0.0f || f6 <= 0.0f) {
                                                fAbs = 0.0f;
                                            } else {
                                                fAbs = i12 == 1 ? Math.abs(f6 / f5) : Math.abs(f5 / f6);
                                            }
                                        } catch (NumberFormatException unused2) {
                                        }
                                    }
                                }
                                if (fAbs > 0.0f) {
                                    dVarB3.f3068L = fAbs;
                                    dVarB3.f3069M = i12;
                                }
                            }
                            float f7 = eVar4.f3312D;
                            float[] fArr = dVarB3.f3082Z;
                            fArr[0] = f7;
                            fArr[1] = eVar4.f3313E;
                            dVarB3.f3080X = eVar4.F;
                            dVarB3.f3081Y = eVar4.f3314G;
                            int i40 = eVar4.f3315H;
                            int i41 = eVar4.f3317J;
                            int i42 = eVar4.f3319L;
                            float f8 = eVar4.f3321N;
                            dVarB3.f3092j = i40;
                            dVarB3.f3095m = i41;
                            if (i42 == Integer.MAX_VALUE) {
                                i42 = 0;
                            }
                            dVarB3.f3096n = i42;
                            dVarB3.f3097o = f8;
                            if (f8 > 0.0f && f8 < 1.0f && i40 == 0) {
                                dVarB3.f3092j = 2;
                            }
                            int i43 = eVar4.f3316I;
                            int i44 = eVar4.f3318K;
                            int i45 = eVar4.f3320M;
                            float f9 = eVar4.f3322O;
                            dVarB3.f3093k = i43;
                            dVarB3.f3098p = i44;
                            if (i45 == Integer.MAX_VALUE) {
                                i45 = 0;
                            }
                            dVarB3.f3099q = i45;
                            dVarB3.f3100r = f9;
                            if (f9 > 0.0f && f9 < 1.0f && i43 == 0) {
                                dVarB3.f3093k = 2;
                            }
                        }
                    }
                    i28++;
                    constraintLayout = this;
                    childCount2 = i5;
                    eVar3 = eVar2;
                }
            }
            eVar = eVar3;
            if (z2) {
                ArrayList arrayList4 = (ArrayList) eVar.f3110e0.b;
                arrayList4.clear();
                int size2 = eVar.f3109d0.size();
                for (int i46 = 0; i46 < size2; i46++) {
                    d dVar13 = (d) eVar.f3109d0.get(i46);
                    int[] iArr = dVar13.f3087c0;
                    int i47 = iArr[0];
                    if (i47 == 3 || i47 == 4 || (i4 = iArr[1]) == 3 || i4 == 4) {
                        arrayList4.add(dVar13);
                    }
                }
                eVar.f3111f0.b = true;
            }
        } else {
            eVar = eVar3;
        }
        e(eVar, this.f1125i, i2, i3);
        int iL = eVar.l();
        int i48 = eVar.i();
        boolean z4 = eVar.f3121q0;
        boolean z5 = eVar.f3122r0;
        f fVar = this.f1131o;
        int i49 = fVar.f3370e;
        int iResolveSizeAndState = View.resolveSizeAndState(iL + fVar.f3369d, i2, 0);
        int iResolveSizeAndState2 = View.resolveSizeAndState(i48 + i49, i3, 0) & 16777215;
        int iMin = Math.min(this.f, iResolveSizeAndState & 16777215);
        int iMin2 = Math.min(this.g, iResolveSizeAndState2);
        if (z4) {
            iMin |= 16777216;
        }
        if (z5) {
            iMin2 |= 16777216;
        }
        setMeasuredDimension(iMin, iMin2);
    }

    @Override // android.view.ViewGroup
    public final void onViewAdded(View view) {
        super.onViewAdded(view);
        d dVarB = b(view);
        if ((view instanceof o) && !(dVarB instanceof p032t.h)) {
            p036v.e eVar = (p036v.e) view.getLayoutParams();
            p032t.h hVar = new p032t.h();
            eVar.f3351k0 = hVar;
            eVar.f3332Y = true;
            hVar.B(eVar.f3325R);
        }
        if (view instanceof c) {
            c cVar = (c) view;
            cVar.g();
            ((p036v.e) view.getLayoutParams()).f3333Z = true;
            ArrayList arrayList = this.b;
            if (!arrayList.contains(cVar)) {
                arrayList.add(cVar);
            }
        }
        this.f1120a.put(view.getId(), view);
        this.f1124h = true;
    }

    @Override // android.view.ViewGroup
    public void onViewRemoved(View view) {
        super.onViewRemoved(view);
        this.f1120a.remove(view.getId());
        d dVarB = b(view);
        this.f1121c.f3109d0.remove(dVarB);
        dVarB.f3065I = null;
        this.b.remove(view);
        this.f1124h = true;
    }

    @Override // android.view.View, android.view.ViewParent
    public final void requestLayout() {
        this.f1124h = true;
        super.requestLayout();
    }

    public void setConstraintSet(m mVar) {
        this.f1126j = mVar;
    }

    @Override // android.view.View
    public void setId(int i2) {
        int id = getId();
        SparseArray sparseArray = this.f1120a;
        sparseArray.remove(id);
        super.setId(i2);
        sparseArray.put(getId(), this);
    }

    public void setMaxHeight(int i2) {
        if (i2 == this.g) {
            return;
        }
        this.g = i2;
        requestLayout();
    }

    public void setMaxWidth(int i2) {
        if (i2 == this.f) {
            return;
        }
        this.f = i2;
        requestLayout();
    }

    public void setMinHeight(int i2) {
        if (i2 == this.f1123e) {
            return;
        }
        this.f1123e = i2;
        requestLayout();
    }

    public void setMinWidth(int i2) {
        if (i2 == this.f1122d) {
            return;
        }
        this.f1122d = i2;
        requestLayout();
    }

    public void setOnConstraintsChanged(n nVar) {
        i iVar = this.f1127k;
        if (iVar != null) {
            iVar.getClass();
        }
    }

    public void setOptimizationLevel(int i2) {
        this.f1125i = i2;
        this.f1121c.f3120p0 = i2;
        p030s.e.f3001p = (i2 & 256) == 256;
    }

    @Override // android.view.ViewGroup
    public final boolean shouldDelayChildPressedState() {
        return false;
    }

    public ConstraintLayout(Context context, AttributeSet attributeSet, int i2) {
        super(context, attributeSet, i2);
        this.f1120a = new SparseArray();
        this.b = new ArrayList(4);
        this.f1121c = new e();
        this.f1122d = 0;
        this.f1123e = 0;
        this.f = Integer.MAX_VALUE;
        this.g = Integer.MAX_VALUE;
        this.f1124h = true;
        this.f1125i = 263;
        this.f1126j = null;
        this.f1127k = null;
        this.f1128l = -1;
        this.f1129m = new HashMap();
        this.f1130n = new SparseArray();
        this.f1131o = new f(this);
        c(attributeSet, i2);
    }

    @Override // android.view.ViewGroup
    public final ViewGroup.LayoutParams generateLayoutParams(ViewGroup.LayoutParams layoutParams) {
        p036v.e eVar = new p036v.e(layoutParams);
        eVar.f3334a = -1;
        eVar.b = -1;
        eVar.f3337c = -1.0f;
        eVar.f3339d = -1;
        eVar.f3341e = -1;
        eVar.f = -1;
        eVar.g = -1;
        eVar.f3344h = -1;
        eVar.f3346i = -1;
        eVar.f3348j = -1;
        eVar.f3350k = -1;
        eVar.f3352l = -1;
        eVar.f3353m = -1;
        eVar.f3354n = 0;
        eVar.f3355o = 0.0f;
        eVar.f3356p = -1;
        eVar.f3357q = -1;
        eVar.f3358r = -1;
        eVar.f3359s = -1;
        eVar.f3360t = -1;
        eVar.f3361u = -1;
        eVar.f3362v = -1;
        eVar.f3363w = -1;
        eVar.f3364x = -1;
        eVar.f3365y = -1;
        eVar.f3366z = 0.5f;
        eVar.f3309A = 0.5f;
        eVar.f3310B = null;
        eVar.f3311C = 1;
        eVar.f3312D = -1.0f;
        eVar.f3313E = -1.0f;
        eVar.F = 0;
        eVar.f3314G = 0;
        eVar.f3315H = 0;
        eVar.f3316I = 0;
        eVar.f3317J = 0;
        eVar.f3318K = 0;
        eVar.f3319L = 0;
        eVar.f3320M = 0;
        eVar.f3321N = 1.0f;
        eVar.f3322O = 1.0f;
        eVar.f3323P = -1;
        eVar.f3324Q = -1;
        eVar.f3325R = -1;
        eVar.f3326S = false;
        eVar.f3327T = false;
        eVar.f3328U = null;
        eVar.f3329V = true;
        eVar.f3330W = true;
        eVar.f3331X = false;
        eVar.f3332Y = false;
        eVar.f3333Z = false;
        eVar.f3335a0 = -1;
        eVar.f3336b0 = -1;
        eVar.f3338c0 = -1;
        eVar.f3340d0 = -1;
        eVar.f3342e0 = -1;
        eVar.f3343f0 = -1;
        eVar.g0 = 0.5f;
        eVar.f3351k0 = new d();
        return eVar;
    }
}
