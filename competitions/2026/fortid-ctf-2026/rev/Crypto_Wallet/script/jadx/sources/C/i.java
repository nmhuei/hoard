package C;

import H.l;
import android.content.Context;
import android.content.res.AssetManager;
import android.content.res.Resources;
import android.graphics.Typeface;
import android.graphics.fonts.FontVariationAxis;
import android.net.Uri;
import android.os.ParcelFileDescriptor;
import android.util.Log;
import java.io.File;
import java.io.IOException;
import java.lang.reflect.Array;
import java.lang.reflect.Constructor;
import java.lang.reflect.InvocationTargetException;
import java.lang.reflect.Method;
import java.nio.ByteBuffer;
import java.util.Collections;
import java.util.HashMap;
import java.util.Map;

/* JADX INFO: loaded from: classes.dex */
public class i extends A.a {

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public static Class f52l = null;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public static Constructor f53m = null;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public static Method f54n = null;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public static Method f55o = null;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public static boolean f56p = false;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final Class f57e;
    public final Constructor f;
    public final Method g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final Method f58h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final Method f59i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final Method f60j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final Method f61k;

    public i() throws NoSuchMethodException {
        Method methodJ0;
        Constructor<?> constructor;
        Method methodI0;
        Method method;
        Method method2;
        Method method3;
        Class<?> cls = null;
        try {
            Class<?> cls2 = Class.forName("android.graphics.FontFamily");
            constructor = cls2.getConstructor(null);
            methodI0 = I0(cls2);
            Class cls3 = Integer.TYPE;
            method = cls2.getMethod("addFontFromBuffer", ByteBuffer.class, cls3, FontVariationAxis[].class, cls3, cls3);
            method2 = cls2.getMethod("freeze", null);
            method3 = cls2.getMethod("abortCreation", null);
            methodJ0 = J0(cls2);
            cls = cls2;
        } catch (ClassNotFoundException | NoSuchMethodException e2) {
            Log.e("TypefaceCompatApi26Impl", "Unable to collect necessary methods for class ".concat(e2.getClass().getName()), e2);
            methodJ0 = null;
            constructor = null;
            methodI0 = null;
            method = null;
            method2 = null;
            method3 = null;
        }
        this.f57e = cls;
        this.f = constructor;
        this.g = methodI0;
        this.f58h = method;
        this.f59i = method2;
        this.f60j = method3;
        this.f61k = methodJ0;
    }

    public static boolean C0(Object obj, String str, int i2, boolean z2) throws NoSuchMethodException {
        F0();
        try {
            return ((Boolean) f54n.invoke(obj, str, Integer.valueOf(i2), Boolean.valueOf(z2))).booleanValue();
        } catch (IllegalAccessException | InvocationTargetException e2) {
            throw new RuntimeException(e2);
        }
    }

    public static void F0() throws NoSuchMethodException {
        Method method;
        Class<?> cls;
        Method method2;
        if (f56p) {
            return;
        }
        f56p = true;
        Constructor<?> constructor = null;
        try {
            cls = Class.forName("android.graphics.FontFamily");
            Constructor<?> constructor2 = cls.getConstructor(null);
            method2 = cls.getMethod("addFontWeightStyle", String.class, Integer.TYPE, Boolean.TYPE);
            method = Typeface.class.getMethod("createFromFamiliesWithDefault", Array.newInstance(cls, 1).getClass());
            constructor = constructor2;
        } catch (ClassNotFoundException | NoSuchMethodException e2) {
            Log.e("TypefaceCompatApi21Impl", e2.getClass().getName(), e2);
            method = null;
            cls = null;
            method2 = null;
        }
        f53m = constructor;
        f52l = cls;
        f54n = method2;
        f55o = method;
    }

    public static Method I0(Class cls) {
        Class cls2 = Integer.TYPE;
        return cls.getMethod("addFontFromAssetManager", AssetManager.class, String.class, cls2, Boolean.TYPE, cls2, cls2, cls2, FontVariationAxis[].class);
    }

    public final void A0(Object obj) {
        try {
            this.f60j.invoke(obj, null);
        } catch (IllegalAccessException | InvocationTargetException unused) {
        }
    }

    public final boolean B0(Context context, Object obj, String str, int i2, int i3, int i4, FontVariationAxis[] fontVariationAxisArr) {
        try {
            return ((Boolean) this.g.invoke(obj, context.getAssets(), str, 0, Boolean.FALSE, Integer.valueOf(i2), Integer.valueOf(i3), Integer.valueOf(i4), fontVariationAxisArr)).booleanValue();
        } catch (IllegalAccessException | InvocationTargetException unused) {
            return false;
        }
    }

    public Typeface D0(Object obj) {
        try {
            Object objNewInstance = Array.newInstance((Class<?>) this.f57e, 1);
            Array.set(objNewInstance, 0, obj);
            return (Typeface) this.f61k.invoke(null, objNewInstance, -1, -1);
        } catch (IllegalAccessException | InvocationTargetException unused) {
            return null;
        }
    }

    public final boolean E0(Object obj) {
        try {
            return ((Boolean) this.f59i.invoke(obj, null)).booleanValue();
        } catch (IllegalAccessException | InvocationTargetException unused) {
            return false;
        }
    }

    public final boolean G0() {
        Method method = this.g;
        if (method == null) {
            Log.w("TypefaceCompatApi26Impl", "Unable to collect necessary private methods. Fallback to legacy implementation.");
        }
        return method != null;
    }

    public final Object H0() {
        try {
            return this.f.newInstance(null);
        } catch (IllegalAccessException | InstantiationException | InvocationTargetException unused) {
            return null;
        }
    }

    public Method J0(Class cls) throws NoSuchMethodException {
        Class<?> cls2 = Array.newInstance((Class<?>) cls, 1).getClass();
        Class cls3 = Integer.TYPE;
        Method declaredMethod = Typeface.class.getDeclaredMethod("createFromFamiliesWithDefault", cls2, cls3, cls3);
        declaredMethod.setAccessible(true);
        return declaredMethod;
    }

    @Override // A.a
    public final Typeface u(Context context, B.f fVar, Resources resources, int i2) throws NoSuchMethodException {
        if (G0()) {
            Object objH0 = H0();
            if (objH0 == null) {
                return null;
            }
            for (B.g gVar : fVar.f14a) {
                if (!B0(context, objH0, gVar.f15a, gVar.f18e, gVar.b, gVar.f16c ? 1 : 0, FontVariationAxis.fromFontVariationSettings(gVar.f17d))) {
                    A0(objH0);
                    return null;
                }
            }
            if (E0(objH0)) {
                return D0(objH0);
            }
            return null;
        }
        F0();
        try {
            Object objNewInstance = f53m.newInstance(null);
            for (B.g gVar2 : fVar.f14a) {
                File fileR = A.a.R(context);
                if (fileR == null) {
                    return null;
                }
                try {
                    if (!A.a.r(fileR, resources, gVar2.f) || !C0(objNewInstance, fileR.getPath(), gVar2.b, gVar2.f16c)) {
                        return null;
                    }
                    fileR.delete();
                } catch (RuntimeException unused) {
                } finally {
                    fileR.delete();
                }
            }
            F0();
            try {
                Object objNewInstance2 = Array.newInstance((Class<?>) f52l, 1);
                Array.set(objNewInstance2, 0, objNewInstance);
                return (Typeface) f55o.invoke(null, objNewInstance2);
            } catch (IllegalAccessException | InvocationTargetException e2) {
                throw new RuntimeException(e2);
            }
        } catch (IllegalAccessException | InstantiationException | InvocationTargetException e3) {
            throw new RuntimeException(e3);
        }
    }

    @Override // A.a
    public final Typeface v(Context context, l[] lVarArr, int i2) {
        Typeface typefaceD0;
        boolean zBooleanValue;
        if (lVarArr.length < 1) {
            return null;
        }
        if (!G0()) {
            l lVarC = C(lVarArr, i2);
            try {
                ParcelFileDescriptor parcelFileDescriptorOpenFileDescriptor = context.getContentResolver().openFileDescriptor(lVarC.f207a, "r", null);
                if (parcelFileDescriptorOpenFileDescriptor == null) {
                    if (parcelFileDescriptorOpenFileDescriptor != null) {
                        parcelFileDescriptorOpenFileDescriptor.close();
                    }
                    return null;
                }
                try {
                    Typeface typefaceBuild = new Typeface.Builder(parcelFileDescriptorOpenFileDescriptor.getFileDescriptor()).setWeight(lVarC.f208c).setItalic(lVarC.f209d).build();
                    parcelFileDescriptorOpenFileDescriptor.close();
                    return typefaceBuild;
                } catch (Throwable th) {
                    try {
                        parcelFileDescriptorOpenFileDescriptor.close();
                    } catch (Throwable th2) {
                        th.addSuppressed(th2);
                    }
                    throw th;
                }
            } catch (IOException unused) {
                return null;
            }
        }
        HashMap map = new HashMap();
        for (l lVar : lVarArr) {
            if (lVar.f210e == 0) {
                Uri uri = lVar.f207a;
                if (!map.containsKey(uri)) {
                    map.put(uri, A.a.e0(context, uri));
                }
            }
        }
        Map mapUnmodifiableMap = Collections.unmodifiableMap(map);
        Object objH0 = H0();
        if (objH0 == null) {
            return null;
        }
        int length = lVarArr.length;
        int i3 = 0;
        boolean z2 = false;
        while (i3 < length) {
            l lVar2 = lVarArr[i3];
            ByteBuffer byteBuffer = (ByteBuffer) mapUnmodifiableMap.get(lVar2.f207a);
            if (byteBuffer != null) {
                try {
                    zBooleanValue = ((Boolean) this.f58h.invoke(objH0, byteBuffer, Integer.valueOf(lVar2.b), null, Integer.valueOf(lVar2.f208c), Integer.valueOf(lVar2.f209d ? 1 : 0))).booleanValue();
                } catch (IllegalAccessException | InvocationTargetException unused2) {
                    zBooleanValue = false;
                }
                if (!zBooleanValue) {
                    A0(objH0);
                    return null;
                }
                z2 = true;
            }
            i3++;
            z2 = z2;
        }
        if (!z2) {
            A0(objH0);
            return null;
        }
        if (E0(objH0) && (typefaceD0 = D0(objH0)) != null) {
            return Typeface.create(typefaceD0, i2);
        }
        return null;
    }

    @Override // A.a
    public final Typeface x(Context context, Resources resources, int i2, String str, int i3) {
        if (!G0()) {
            return super.x(context, resources, i2, str, i3);
        }
        Object objH0 = H0();
        if (objH0 == null) {
            return null;
        }
        if (!B0(context, objH0, str, 0, -1, -1, null)) {
            A0(objH0);
            return null;
        }
        if (E0(objH0)) {
            return D0(objH0);
        }
        return null;
    }
}
