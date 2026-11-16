package p036v;

import android.content.Context;
import android.content.res.TypedArray;
import android.content.res.XmlResourceParser;
import android.graphics.drawable.ColorDrawable;
import android.graphics.drawable.Drawable;
import android.util.AttributeSet;
import android.util.Log;
import android.util.SparseIntArray;
import android.util.Xml;
import android.view.View;
import android.view.ViewGroup;
import androidx.constraintlayout.widget.ConstraintLayout;
import java.io.IOException;
import java.lang.reflect.InvocationTargetException;
import java.lang.reflect.Method;
import java.util.Arrays;
import java.util.HashMap;
import java.util.HashSet;
import org.xmlpull.v1.XmlPullParserException;
import p029r.a;
import p030s.h;

/* JADX INFO: loaded from: classes.dex */
public final class m {

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public static final int[] f3453d = {0, 4, 8};

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public static final SparseIntArray f3454e;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final HashMap f3455a = new HashMap();
    public final boolean b = true;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final HashMap f3456c = new HashMap();

    static {
        SparseIntArray sparseIntArray = new SparseIntArray();
        f3454e = sparseIntArray;
        sparseIntArray.append(76, 25);
        sparseIntArray.append(77, 26);
        sparseIntArray.append(79, 29);
        sparseIntArray.append(80, 30);
        sparseIntArray.append(86, 36);
        sparseIntArray.append(85, 35);
        sparseIntArray.append(58, 4);
        sparseIntArray.append(57, 3);
        sparseIntArray.append(55, 1);
        sparseIntArray.append(94, 6);
        sparseIntArray.append(95, 7);
        sparseIntArray.append(65, 17);
        sparseIntArray.append(66, 18);
        sparseIntArray.append(67, 19);
        sparseIntArray.append(0, 27);
        sparseIntArray.append(81, 32);
        sparseIntArray.append(82, 33);
        sparseIntArray.append(64, 10);
        sparseIntArray.append(63, 9);
        sparseIntArray.append(98, 13);
        sparseIntArray.append(101, 16);
        sparseIntArray.append(99, 14);
        sparseIntArray.append(96, 11);
        sparseIntArray.append(100, 15);
        sparseIntArray.append(97, 12);
        sparseIntArray.append(89, 40);
        sparseIntArray.append(74, 39);
        sparseIntArray.append(73, 41);
        sparseIntArray.append(88, 42);
        sparseIntArray.append(72, 20);
        sparseIntArray.append(87, 37);
        sparseIntArray.append(62, 5);
        sparseIntArray.append(75, 82);
        sparseIntArray.append(84, 82);
        sparseIntArray.append(78, 82);
        sparseIntArray.append(56, 82);
        sparseIntArray.append(54, 82);
        sparseIntArray.append(5, 24);
        sparseIntArray.append(7, 28);
        sparseIntArray.append(23, 31);
        sparseIntArray.append(24, 8);
        sparseIntArray.append(6, 34);
        sparseIntArray.append(8, 2);
        sparseIntArray.append(3, 23);
        sparseIntArray.append(4, 21);
        sparseIntArray.append(2, 22);
        sparseIntArray.append(13, 43);
        sparseIntArray.append(26, 44);
        sparseIntArray.append(21, 45);
        sparseIntArray.append(22, 46);
        sparseIntArray.append(20, 60);
        sparseIntArray.append(18, 47);
        sparseIntArray.append(19, 48);
        sparseIntArray.append(14, 49);
        sparseIntArray.append(15, 50);
        sparseIntArray.append(16, 51);
        sparseIntArray.append(17, 52);
        sparseIntArray.append(25, 53);
        sparseIntArray.append(90, 54);
        sparseIntArray.append(68, 55);
        sparseIntArray.append(91, 56);
        sparseIntArray.append(69, 57);
        sparseIntArray.append(92, 58);
        sparseIntArray.append(70, 59);
        sparseIntArray.append(59, 61);
        sparseIntArray.append(61, 62);
        sparseIntArray.append(60, 63);
        sparseIntArray.append(27, 64);
        sparseIntArray.append(106, 65);
        sparseIntArray.append(33, 66);
        sparseIntArray.append(107, 67);
        sparseIntArray.append(103, 79);
        sparseIntArray.append(1, 38);
        sparseIntArray.append(102, 68);
        sparseIntArray.append(93, 69);
        sparseIntArray.append(71, 70);
        sparseIntArray.append(31, 71);
        sparseIntArray.append(29, 72);
        sparseIntArray.append(30, 73);
        sparseIntArray.append(32, 74);
        sparseIntArray.append(28, 75);
        sparseIntArray.append(104, 76);
        sparseIntArray.append(83, 77);
        sparseIntArray.append(108, 78);
        sparseIntArray.append(53, 80);
        sparseIntArray.append(52, 81);
    }

    public static int[] c(a aVar, String str) {
        int iIntValue;
        String[] strArrSplit = str.split(",");
        Context context = aVar.getContext();
        int[] iArr = new int[strArrSplit.length];
        int i2 = 0;
        int i3 = 0;
        while (i2 < strArrSplit.length) {
            String strTrim = strArrSplit[i2].trim();
            Object obj = null;
            try {
                iIntValue = p.class.getField(strTrim).getInt(null);
            } catch (Exception unused) {
                iIntValue = 0;
            }
            if (iIntValue == 0) {
                iIntValue = context.getResources().getIdentifier(strTrim, "id", context.getPackageName());
            }
            if (iIntValue == 0 && aVar.isInEditMode() && (aVar.getParent() instanceof ConstraintLayout)) {
                ConstraintLayout constraintLayout = (ConstraintLayout) aVar.getParent();
                if (strTrim != null) {
                    HashMap map = constraintLayout.f1129m;
                    if (map != null && map.containsKey(strTrim)) {
                        obj = constraintLayout.f1129m.get(strTrim);
                    }
                } else {
                    constraintLayout.getClass();
                }
                if (obj != null && (obj instanceof Integer)) {
                    iIntValue = ((Integer) obj).intValue();
                }
            }
            iArr[i3] = iIntValue;
            i2++;
            i3++;
        }
        return i3 != strArrSplit.length ? Arrays.copyOf(iArr, i3) : iArr;
    }

    public static h d(Context context, AttributeSet attributeSet) {
        h hVar = new h();
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, q.f3457a);
        int indexCount = typedArrayObtainStyledAttributes.getIndexCount();
        for (int i2 = 0; i2 < indexCount; i2++) {
            int index = typedArrayObtainStyledAttributes.getIndex(i2);
            k kVar = hVar.b;
            j jVar = hVar.f3376c;
            l lVar = hVar.f3378e;
            i iVar = hVar.f3377d;
            if (index != 1 && 23 != index && 24 != index) {
                jVar.getClass();
                iVar.getClass();
                lVar.getClass();
            }
            SparseIntArray sparseIntArray = f3454e;
            switch (sparseIntArray.get(index)) {
                case 1:
                    iVar.f3424o = f(typedArrayObtainStyledAttributes, index, iVar.f3424o);
                    break;
                case 2:
                    iVar.F = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, iVar.F);
                    break;
                case 3:
                    iVar.f3423n = f(typedArrayObtainStyledAttributes, index, iVar.f3423n);
                    break;
                case 4:
                    iVar.f3422m = f(typedArrayObtainStyledAttributes, index, iVar.f3422m);
                    break;
                case 5:
                    iVar.f3431v = typedArrayObtainStyledAttributes.getString(index);
                    break;
                case 6:
                    iVar.f3435z = typedArrayObtainStyledAttributes.getDimensionPixelOffset(index, iVar.f3435z);
                    break;
                case 7:
                    iVar.f3380A = typedArrayObtainStyledAttributes.getDimensionPixelOffset(index, iVar.f3380A);
                    break;
                case 8:
                    iVar.f3385G = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, iVar.f3385G);
                    break;
                case 9:
                    iVar.f3428s = f(typedArrayObtainStyledAttributes, index, iVar.f3428s);
                    break;
                case 10:
                    iVar.f3427r = f(typedArrayObtainStyledAttributes, index, iVar.f3427r);
                    break;
                case 11:
                    iVar.f3390L = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, iVar.f3390L);
                    break;
                case 12:
                    iVar.f3391M = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, iVar.f3391M);
                    break;
                case 13:
                    iVar.f3387I = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, iVar.f3387I);
                    break;
                case 14:
                    iVar.f3389K = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, iVar.f3389K);
                    break;
                case 15:
                    iVar.f3392N = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, iVar.f3392N);
                    break;
                case 16:
                    iVar.f3388J = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, iVar.f3388J);
                    break;
                case 17:
                    iVar.f3410d = typedArrayObtainStyledAttributes.getDimensionPixelOffset(index, iVar.f3410d);
                    break;
                case 18:
                    iVar.f3412e = typedArrayObtainStyledAttributes.getDimensionPixelOffset(index, iVar.f3412e);
                    break;
                case 19:
                    iVar.f = typedArrayObtainStyledAttributes.getFloat(index, iVar.f);
                    break;
                case 20:
                    iVar.f3429t = typedArrayObtainStyledAttributes.getFloat(index, iVar.f3429t);
                    break;
                case 21:
                    iVar.f3408c = typedArrayObtainStyledAttributes.getLayoutDimension(index, iVar.f3408c);
                    break;
                case 22:
                    int i3 = typedArrayObtainStyledAttributes.getInt(index, kVar.f3440a);
                    kVar.f3440a = i3;
                    kVar.f3440a = f3453d[i3];
                    break;
                case 23:
                    iVar.b = typedArrayObtainStyledAttributes.getLayoutDimension(index, iVar.b);
                    break;
                case 24:
                    iVar.f3382C = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, iVar.f3382C);
                    break;
                case 25:
                    iVar.g = f(typedArrayObtainStyledAttributes, index, iVar.g);
                    break;
                case 26:
                    iVar.f3415h = f(typedArrayObtainStyledAttributes, index, iVar.f3415h);
                    break;
                case 27:
                    iVar.f3381B = typedArrayObtainStyledAttributes.getInt(index, iVar.f3381B);
                    break;
                case 28:
                    iVar.f3383D = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, iVar.f3383D);
                    break;
                case 29:
                    iVar.f3417i = f(typedArrayObtainStyledAttributes, index, iVar.f3417i);
                    break;
                case 30:
                    iVar.f3419j = f(typedArrayObtainStyledAttributes, index, iVar.f3419j);
                    break;
                case 31:
                    iVar.f3386H = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, iVar.f3386H);
                    break;
                case 32:
                    iVar.f3425p = f(typedArrayObtainStyledAttributes, index, iVar.f3425p);
                    break;
                case 33:
                    iVar.f3426q = f(typedArrayObtainStyledAttributes, index, iVar.f3426q);
                    break;
                case 34:
                    iVar.f3384E = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, iVar.f3384E);
                    break;
                case 35:
                    iVar.f3421l = f(typedArrayObtainStyledAttributes, index, iVar.f3421l);
                    break;
                case 36:
                    iVar.f3420k = f(typedArrayObtainStyledAttributes, index, iVar.f3420k);
                    break;
                case 37:
                    iVar.f3430u = typedArrayObtainStyledAttributes.getFloat(index, iVar.f3430u);
                    break;
                case 38:
                    hVar.f3375a = typedArrayObtainStyledAttributes.getResourceId(index, hVar.f3375a);
                    break;
                case 39:
                    iVar.f3394P = typedArrayObtainStyledAttributes.getFloat(index, iVar.f3394P);
                    break;
                case 40:
                    iVar.f3393O = typedArrayObtainStyledAttributes.getFloat(index, iVar.f3393O);
                    break;
                case 41:
                    iVar.f3395Q = typedArrayObtainStyledAttributes.getInt(index, iVar.f3395Q);
                    break;
                case 42:
                    iVar.f3396R = typedArrayObtainStyledAttributes.getInt(index, iVar.f3396R);
                    break;
                case 43:
                    kVar.f3441c = typedArrayObtainStyledAttributes.getFloat(index, kVar.f3441c);
                    break;
                case 44:
                    lVar.f3451k = true;
                    lVar.f3452l = typedArrayObtainStyledAttributes.getDimension(index, lVar.f3452l);
                    break;
                case 45:
                    lVar.b = typedArrayObtainStyledAttributes.getFloat(index, lVar.b);
                    break;
                case 46:
                    lVar.f3445c = typedArrayObtainStyledAttributes.getFloat(index, lVar.f3445c);
                    break;
                case 47:
                    lVar.f3446d = typedArrayObtainStyledAttributes.getFloat(index, lVar.f3446d);
                    break;
                case 48:
                    lVar.f3447e = typedArrayObtainStyledAttributes.getFloat(index, lVar.f3447e);
                    break;
                case 49:
                    lVar.f = typedArrayObtainStyledAttributes.getDimension(index, lVar.f);
                    break;
                case 50:
                    lVar.g = typedArrayObtainStyledAttributes.getDimension(index, lVar.g);
                    break;
                case 51:
                    lVar.f3448h = typedArrayObtainStyledAttributes.getDimension(index, lVar.f3448h);
                    break;
                case 52:
                    lVar.f3449i = typedArrayObtainStyledAttributes.getDimension(index, lVar.f3449i);
                    break;
                case 53:
                    lVar.f3450j = typedArrayObtainStyledAttributes.getDimension(index, lVar.f3450j);
                    break;
                case 54:
                    iVar.f3397S = typedArrayObtainStyledAttributes.getInt(index, iVar.f3397S);
                    break;
                case 55:
                    iVar.f3398T = typedArrayObtainStyledAttributes.getInt(index, iVar.f3398T);
                    break;
                case 56:
                    iVar.f3399U = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, iVar.f3399U);
                    break;
                case 57:
                    iVar.f3400V = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, iVar.f3400V);
                    break;
                case 58:
                    iVar.f3401W = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, iVar.f3401W);
                    break;
                case 59:
                    iVar.f3402X = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, iVar.f3402X);
                    break;
                case 60:
                    lVar.f3444a = typedArrayObtainStyledAttributes.getFloat(index, lVar.f3444a);
                    break;
                case 61:
                    iVar.f3432w = f(typedArrayObtainStyledAttributes, index, iVar.f3432w);
                    break;
                case 62:
                    iVar.f3433x = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, iVar.f3433x);
                    break;
                case 63:
                    iVar.f3434y = typedArrayObtainStyledAttributes.getFloat(index, iVar.f3434y);
                    break;
                case 64:
                    jVar.f3437a = f(typedArrayObtainStyledAttributes, index, jVar.f3437a);
                    break;
                case 65:
                    if (typedArrayObtainStyledAttributes.peekValue(index).type == 3) {
                        typedArrayObtainStyledAttributes.getString(index);
                        jVar.getClass();
                    } else {
                        String str = a.f2965a[typedArrayObtainStyledAttributes.getInteger(index, 0)];
                        jVar.getClass();
                    }
                    break;
                case 66:
                    typedArrayObtainStyledAttributes.getInt(index, 0);
                    jVar.getClass();
                    break;
                case 67:
                    jVar.f3439d = typedArrayObtainStyledAttributes.getFloat(index, jVar.f3439d);
                    break;
                case 68:
                    kVar.f3442d = typedArrayObtainStyledAttributes.getFloat(index, kVar.f3442d);
                    break;
                case 69:
                    iVar.f3403Y = typedArrayObtainStyledAttributes.getFloat(index, 1.0f);
                    break;
                case 70:
                    iVar.f3404Z = typedArrayObtainStyledAttributes.getFloat(index, 1.0f);
                    break;
                case 71:
                    Log.e("ConstraintSet", "CURRENTLY UNSUPPORTED");
                    break;
                case 72:
                    iVar.f3406a0 = typedArrayObtainStyledAttributes.getInt(index, iVar.f3406a0);
                    break;
                case 73:
                    iVar.f3407b0 = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, iVar.f3407b0);
                    break;
                case 74:
                    iVar.f3413e0 = typedArrayObtainStyledAttributes.getString(index);
                    break;
                case 75:
                    iVar.f3418i0 = typedArrayObtainStyledAttributes.getBoolean(index, iVar.f3418i0);
                    break;
                case 76:
                    jVar.b = typedArrayObtainStyledAttributes.getInt(index, jVar.b);
                    break;
                case 77:
                    iVar.f3414f0 = typedArrayObtainStyledAttributes.getString(index);
                    break;
                case 78:
                    kVar.b = typedArrayObtainStyledAttributes.getInt(index, kVar.b);
                    break;
                case 79:
                    jVar.f3438c = typedArrayObtainStyledAttributes.getFloat(index, jVar.f3438c);
                    break;
                case 80:
                    iVar.g0 = typedArrayObtainStyledAttributes.getBoolean(index, iVar.g0);
                    break;
                case 81:
                    iVar.f3416h0 = typedArrayObtainStyledAttributes.getBoolean(index, iVar.f3416h0);
                    break;
                case 82:
                    Log.w("ConstraintSet", "unused attribute 0x" + Integer.toHexString(index) + "   " + sparseIntArray.get(index));
                    break;
                default:
                    Log.w("ConstraintSet", "Unknown attribute 0x" + Integer.toHexString(index) + "   " + sparseIntArray.get(index));
                    break;
            }
        }
        typedArrayObtainStyledAttributes.recycle();
        return hVar;
    }

    public static int f(TypedArray typedArray, int i2, int i3) {
        int resourceId = typedArray.getResourceId(i2, i3);
        return resourceId == -1 ? typedArray.getInt(i2, -1) : resourceId;
    }

    /* JADX WARN: Can't fix incorrect switch cases order, some code will duplicate */
    public final void a(ConstraintLayout constraintLayout) {
        int i2;
        HashMap map;
        String resourceEntryName;
        m mVar = this;
        int childCount = constraintLayout.getChildCount();
        HashMap map2 = mVar.f3456c;
        HashSet<Integer> hashSet = new HashSet(map2.keySet());
        int i3 = 0;
        while (i3 < childCount) {
            View childAt = constraintLayout.getChildAt(i3);
            int id = childAt.getId();
            if (!map2.containsKey(Integer.valueOf(id))) {
                StringBuilder sb = new StringBuilder("id unknown ");
                try {
                    resourceEntryName = childAt.getContext().getResources().getResourceEntryName(childAt.getId());
                } catch (Exception unused) {
                    resourceEntryName = "UNKNOWN";
                }
                sb.append(resourceEntryName);
                Log.w("ConstraintSet", sb.toString());
            } else {
                if (mVar.b && id == -1) {
                    throw new RuntimeException("All children of ConstraintLayout must have ids to use ConstraintSet");
                }
                if (id != -1) {
                    if (map2.containsKey(Integer.valueOf(id))) {
                        hashSet.remove(Integer.valueOf(id));
                        h hVar = (h) map2.get(Integer.valueOf(id));
                        if (childAt instanceof a) {
                            hVar.f3377d.f3409c0 = 1;
                        }
                        int i4 = hVar.f3377d.f3409c0;
                        if (i4 != -1 && i4 == 1) {
                            a aVar = (a) childAt;
                            aVar.setId(id);
                            i iVar = hVar.f3377d;
                            aVar.setType(iVar.f3406a0);
                            aVar.setMargin(iVar.f3407b0);
                            aVar.setAllowsGoneWidget(iVar.f3418i0);
                            int[] iArr = iVar.f3411d0;
                            if (iArr != null) {
                                aVar.setReferencedIds(iArr);
                            } else {
                                String str = iVar.f3413e0;
                                if (str != null) {
                                    int[] iArrC = c(aVar, str);
                                    iVar.f3411d0 = iArrC;
                                    aVar.setReferencedIds(iArrC);
                                }
                            }
                        }
                        e eVar = (e) childAt.getLayoutParams();
                        eVar.a();
                        hVar.a(eVar);
                        HashMap map3 = hVar.f;
                        Class<?> cls = childAt.getClass();
                        for (String str2 : map3.keySet()) {
                            b bVar = (b) map3.get(str2);
                            int i5 = childCount;
                            String str3 = "set" + str2;
                            try {
                                switch (h.a(bVar.f3300a)) {
                                    case 0:
                                        map = map3;
                                        cls.getMethod(str3, Integer.TYPE).invoke(childAt, Integer.valueOf(bVar.b));
                                        break;
                                    case 1:
                                        map = map3;
                                        cls.getMethod(str3, Float.TYPE).invoke(childAt, Float.valueOf(bVar.f3301c));
                                        break;
                                    case 2:
                                        map = map3;
                                        cls.getMethod(str3, Integer.TYPE).invoke(childAt, Integer.valueOf(bVar.f));
                                        break;
                                    case 3:
                                        Method method = cls.getMethod(str3, Drawable.class);
                                        map = map3;
                                        try {
                                            ColorDrawable colorDrawable = new ColorDrawable();
                                            colorDrawable.setColor(bVar.f);
                                            method.invoke(childAt, colorDrawable);
                                        } catch (IllegalAccessException e2) {
                                            e = e2;
                                            Log.e("TransitionLayout", " Custom Attribute \"" + str2 + "\" not found on " + cls.getName());
                                            e.printStackTrace();
                                        } catch (NoSuchMethodException e3) {
                                            e = e3;
                                            Log.e("TransitionLayout", e.getMessage());
                                            Log.e("TransitionLayout", " Custom Attribute \"" + str2 + "\" not found on " + cls.getName());
                                            Log.e("TransitionLayout", cls.getName() + " must have a method " + str3);
                                        } catch (InvocationTargetException e4) {
                                            e = e4;
                                            Log.e("TransitionLayout", " Custom Attribute \"" + str2 + "\" not found on " + cls.getName());
                                            e.printStackTrace();
                                        }
                                        break;
                                    case 4:
                                        cls.getMethod(str3, CharSequence.class).invoke(childAt, bVar.f3302d);
                                        map = map3;
                                        break;
                                    case 5:
                                        cls.getMethod(str3, Boolean.TYPE).invoke(childAt, Boolean.valueOf(bVar.f3303e));
                                        map = map3;
                                        break;
                                    case 6:
                                        cls.getMethod(str3, Float.TYPE).invoke(childAt, Float.valueOf(bVar.f3301c));
                                        map = map3;
                                        break;
                                    default:
                                        map = map3;
                                        break;
                                }
                            } catch (IllegalAccessException e5) {
                                e = e5;
                                map = map3;
                            } catch (NoSuchMethodException e6) {
                                e = e6;
                                map = map3;
                            } catch (InvocationTargetException e7) {
                                e = e7;
                                map = map3;
                            }
                            childCount = i5;
                            map3 = map;
                        }
                        i2 = childCount;
                        childAt.setLayoutParams(eVar);
                        k kVar = hVar.b;
                        if (kVar.b == 0) {
                            childAt.setVisibility(kVar.f3440a);
                        }
                        childAt.setAlpha(kVar.f3441c);
                        l lVar = hVar.f3378e;
                        childAt.setRotation(lVar.f3444a);
                        childAt.setRotationX(lVar.b);
                        childAt.setRotationY(lVar.f3445c);
                        childAt.setScaleX(lVar.f3446d);
                        childAt.setScaleY(lVar.f3447e);
                        if (!Float.isNaN(lVar.f)) {
                            childAt.setPivotX(lVar.f);
                        }
                        if (!Float.isNaN(lVar.g)) {
                            childAt.setPivotY(lVar.g);
                        }
                        childAt.setTranslationX(lVar.f3448h);
                        childAt.setTranslationY(lVar.f3449i);
                        childAt.setTranslationZ(lVar.f3450j);
                        if (lVar.f3451k) {
                            childAt.setElevation(lVar.f3452l);
                        }
                    } else {
                        i2 = childCount;
                        Log.v("ConstraintSet", "WARNING NO CONSTRAINTS for view " + id);
                    }
                }
                i3++;
                mVar = this;
                childCount = i2;
            }
            i2 = childCount;
            i3++;
            mVar = this;
            childCount = i2;
        }
        for (Integer num : hashSet) {
            h hVar2 = (h) map2.get(num);
            i iVar2 = hVar2.f3377d;
            int i6 = iVar2.f3409c0;
            if (i6 != -1 && i6 == 1) {
                Context context = constraintLayout.getContext();
                a aVar2 = new a(context);
                aVar2.f3304a = new int[32];
                aVar2.f = new HashMap();
                aVar2.f3305c = context;
                p032t.a aVar3 = new p032t.a();
                aVar3.f3038f0 = 0;
                aVar3.g0 = true;
                aVar3.f3039h0 = 0;
                aVar2.f3299i = aVar3;
                aVar2.f3306d = aVar3;
                aVar2.g();
                aVar2.setVisibility(8);
                aVar2.setId(num.intValue());
                int[] iArr2 = iVar2.f3411d0;
                if (iArr2 != null) {
                    aVar2.setReferencedIds(iArr2);
                } else {
                    String str4 = iVar2.f3413e0;
                    if (str4 != null) {
                        int[] iArrC2 = c(aVar2, str4);
                        iVar2.f3411d0 = iArrC2;
                        aVar2.setReferencedIds(iArrC2);
                    }
                }
                aVar2.setType(iVar2.f3406a0);
                aVar2.setMargin(iVar2.f3407b0);
                e eVarA = ConstraintLayout.a();
                aVar2.g();
                hVar2.a(eVarA);
                constraintLayout.addView(aVar2, eVarA);
            }
            if (iVar2.f3405a) {
                View oVar = new o(constraintLayout.getContext());
                oVar.setId(num.intValue());
                e eVarA2 = ConstraintLayout.a();
                hVar2.a(eVarA2);
                constraintLayout.addView(oVar, eVarA2);
            }
        }
    }

    public final void b(ConstraintLayout constraintLayout) {
        m mVar = this;
        int childCount = constraintLayout.getChildCount();
        HashMap map = mVar.f3456c;
        map.clear();
        int i2 = 0;
        while (i2 < childCount) {
            View childAt = constraintLayout.getChildAt(i2);
            e eVar = (e) childAt.getLayoutParams();
            int id = childAt.getId();
            if (mVar.b && id == -1) {
                throw new RuntimeException("All children of ConstraintLayout must have ids to use ConstraintSet");
            }
            if (!map.containsKey(Integer.valueOf(id))) {
                map.put(Integer.valueOf(id), new h());
            }
            h hVar = (h) map.get(Integer.valueOf(id));
            HashMap map2 = mVar.f3455a;
            HashMap map3 = new HashMap();
            Class<?> cls = childAt.getClass();
            for (String str : map2.keySet()) {
                b bVar = (b) map2.get(str);
                try {
                    if (str.equals("BackgroundColor")) {
                        map3.put(str, new b(bVar, Integer.valueOf(((ColorDrawable) childAt.getBackground()).getColor())));
                    } else {
                        map3.put(str, new b(bVar, cls.getMethod("getMap" + str, null).invoke(childAt, null)));
                    }
                } catch (IllegalAccessException e2) {
                    e2.printStackTrace();
                } catch (NoSuchMethodException e3) {
                    e3.printStackTrace();
                } catch (InvocationTargetException e4) {
                    e4.printStackTrace();
                }
            }
            hVar.f = map3;
            hVar.f3375a = id;
            int i3 = eVar.f3339d;
            i iVar = hVar.f3377d;
            iVar.g = i3;
            iVar.f3415h = eVar.f3341e;
            iVar.f3417i = eVar.f;
            iVar.f3419j = eVar.g;
            iVar.f3420k = eVar.f3344h;
            iVar.f3421l = eVar.f3346i;
            iVar.f3422m = eVar.f3348j;
            iVar.f3423n = eVar.f3350k;
            iVar.f3424o = eVar.f3352l;
            iVar.f3425p = eVar.f3356p;
            iVar.f3426q = eVar.f3357q;
            iVar.f3427r = eVar.f3358r;
            iVar.f3428s = eVar.f3359s;
            iVar.f3429t = eVar.f3366z;
            iVar.f3430u = eVar.f3309A;
            iVar.f3431v = eVar.f3310B;
            iVar.f3432w = eVar.f3353m;
            iVar.f3433x = eVar.f3354n;
            iVar.f3434y = eVar.f3355o;
            iVar.f3435z = eVar.f3323P;
            iVar.f3380A = eVar.f3324Q;
            iVar.f3381B = eVar.f3325R;
            iVar.f = eVar.f3337c;
            iVar.f3410d = eVar.f3334a;
            iVar.f3412e = eVar.b;
            iVar.b = ((ViewGroup.MarginLayoutParams) eVar).width;
            iVar.f3408c = ((ViewGroup.MarginLayoutParams) eVar).height;
            iVar.f3382C = ((ViewGroup.MarginLayoutParams) eVar).leftMargin;
            iVar.f3383D = ((ViewGroup.MarginLayoutParams) eVar).rightMargin;
            iVar.f3384E = ((ViewGroup.MarginLayoutParams) eVar).topMargin;
            iVar.F = ((ViewGroup.MarginLayoutParams) eVar).bottomMargin;
            iVar.f3393O = eVar.f3313E;
            iVar.f3394P = eVar.f3312D;
            iVar.f3396R = eVar.f3314G;
            iVar.f3395Q = eVar.F;
            iVar.g0 = eVar.f3326S;
            iVar.f3416h0 = eVar.f3327T;
            iVar.f3397S = eVar.f3315H;
            iVar.f3398T = eVar.f3316I;
            iVar.f3399U = eVar.f3319L;
            iVar.f3400V = eVar.f3320M;
            iVar.f3401W = eVar.f3317J;
            iVar.f3402X = eVar.f3318K;
            iVar.f3403Y = eVar.f3321N;
            iVar.f3404Z = eVar.f3322O;
            iVar.f3414f0 = eVar.f3328U;
            iVar.f3388J = eVar.f3361u;
            iVar.f3390L = eVar.f3363w;
            iVar.f3387I = eVar.f3360t;
            iVar.f3389K = eVar.f3362v;
            iVar.f3392N = eVar.f3364x;
            iVar.f3391M = eVar.f3365y;
            iVar.f3385G = eVar.getMarginEnd();
            iVar.f3386H = eVar.getMarginStart();
            int visibility = childAt.getVisibility();
            k kVar = hVar.b;
            kVar.f3440a = visibility;
            kVar.f3441c = childAt.getAlpha();
            float rotation = childAt.getRotation();
            l lVar = hVar.f3378e;
            lVar.f3444a = rotation;
            lVar.b = childAt.getRotationX();
            lVar.f3445c = childAt.getRotationY();
            lVar.f3446d = childAt.getScaleX();
            lVar.f3447e = childAt.getScaleY();
            float pivotX = childAt.getPivotX();
            float pivotY = childAt.getPivotY();
            if (pivotX != 0.0d || pivotY != 0.0d) {
                lVar.f = pivotX;
                lVar.g = pivotY;
            }
            lVar.f3448h = childAt.getTranslationX();
            lVar.f3449i = childAt.getTranslationY();
            lVar.f3450j = childAt.getTranslationZ();
            if (lVar.f3451k) {
                lVar.f3452l = childAt.getElevation();
            }
            if (childAt instanceof a) {
                a aVar = (a) childAt;
                iVar.f3418i0 = aVar.f3299i.g0;
                iVar.f3411d0 = aVar.getReferencedIds();
                iVar.f3406a0 = aVar.getType();
                iVar.f3407b0 = aVar.getMargin();
            }
            i2++;
            mVar = this;
        }
    }

    public final void e(Context context, int i2) {
        XmlResourceParser xml = context.getResources().getXml(i2);
        try {
            for (int eventType = xml.getEventType(); eventType != 1; eventType = xml.next()) {
                if (eventType == 0) {
                    xml.getName();
                } else if (eventType == 2) {
                    String name = xml.getName();
                    h hVarD = d(context, Xml.asAttributeSet(xml));
                    if (name.equalsIgnoreCase("Guideline")) {
                        hVarD.f3377d.f3405a = true;
                    }
                    this.f3456c.put(Integer.valueOf(hVarD.f3375a), hVarD);
                }
            }
        } catch (IOException e2) {
            e2.printStackTrace();
        } catch (XmlPullParserException e3) {
            e3.printStackTrace();
        }
    }
}
