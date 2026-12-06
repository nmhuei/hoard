package P;

import H0.n;
import N.g;
import Z.AbstractC0058z;
import Z.L;
import Z.X;
import android.content.Context;
import android.content.Intent;
import android.content.pm.ApplicationInfo;
import android.content.pm.PackageManager;
import android.content.pm.ProviderInfo;
import android.content.pm.ResolveInfo;
import android.content.pm.Signature;
import android.content.res.TypedArray;
import android.graphics.drawable.Drawable;
import android.os.Build;
import android.os.Trace;
import android.text.InputFilter;
import android.util.Log;
import android.view.View;
import android.view.ViewGroup;
import android.view.ViewParent;
import android.view.inputmethod.EditorInfo;
import android.view.inputmethod.InputConnection;
import android.widget.TextView;
import androidx.activity.v;
import androidx.emoji2.text.p;
import androidx.emoji2.text.q;
import com.fortid.cryptowallet.R;
import java.io.BufferedReader;
import java.io.IOException;
import java.lang.reflect.Field;
import java.lang.reflect.InvocationTargetException;
import java.lang.reflect.Method;
import java.math.BigInteger;
import java.nio.ByteBuffer;
import java.nio.ByteOrder;
import java.nio.MappedByteBuffer;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Iterator;
import java.util.Set;
import p005d0.x;
import p013j.M0;

/* JADX INFO: loaded from: classes.dex */
public abstract class e implements g {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static long f555a = 0;
    public static Method b = null;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public static boolean f556c = true;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public static boolean f557d = true;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public static Field f558e;
    public static boolean f;

    public static void A(int i2, int i3, byte[] bArr) {
        bArr[i3] = (byte) i2;
        bArr[i3 + 1] = (byte) (i2 >>> 8);
        bArr[i3 + 2] = (byte) (i2 >>> 16);
        bArr[i3 + 3] = (byte) (i2 >>> 24);
    }

    public static boolean B() {
        if (Build.VERSION.SDK_INT >= 29) {
            return p003c0.a.a();
        }
        try {
            if (b == null) {
                f555a = Trace.class.getField("TRACE_TAG_APP").getLong(null);
                b = Trace.class.getMethod("isTagEnabled", Long.TYPE);
            }
            return ((Boolean) b.invoke(null, Long.valueOf(f555a))).booleanValue();
        } catch (Exception e2) {
            if (!(e2 instanceof InvocationTargetException)) {
                Log.v("Trace", "Unable to call isTagEnabled via reflection", e2);
                return false;
            }
            Throwable cause = e2.getCause();
            if (cause instanceof RuntimeException) {
                throw ((RuntimeException) cause);
            }
            throw new RuntimeException(cause);
        }
    }

    public static int C(byte[] bArr, int i2) {
        return (bArr[i2 + 3] << 24) | (bArr[i2] & 255) | ((bArr[i2 + 1] & 255) << 8) | ((bArr[i2 + 2] & 255) << 16);
    }

    public static long D(byte[] bArr, int i2) {
        return ((((long) C(bArr, i2 + 4)) & 4294967295L) << 32) | (((long) C(bArr, i2)) & 4294967295L);
    }

    public static void E(EditorInfo editorInfo, InputConnection inputConnection, TextView textView) {
        if (inputConnection == null || editorInfo.hintText != null) {
            return;
        }
        for (ViewParent parent = textView.getParent(); parent instanceof View; parent = parent.getParent()) {
        }
    }

    public static Q.b O(MappedByteBuffer mappedByteBuffer) throws IOException {
        long j2;
        ByteBuffer byteBufferDuplicate = mappedByteBuffer.duplicate();
        byteBufferDuplicate.order(ByteOrder.BIG_ENDIAN);
        byteBufferDuplicate.position(byteBufferDuplicate.position() + 4);
        int i2 = byteBufferDuplicate.getShort() & 65535;
        if (i2 > 100) {
            throw new IOException("Cannot read metadata.");
        }
        byteBufferDuplicate.position(byteBufferDuplicate.position() + 6);
        int i3 = 0;
        while (true) {
            if (i3 >= i2) {
                j2 = -1;
                break;
            }
            int i4 = byteBufferDuplicate.getInt();
            byteBufferDuplicate.position(byteBufferDuplicate.position() + 4);
            j2 = ((long) byteBufferDuplicate.getInt()) & 4294967295L;
            byteBufferDuplicate.position(byteBufferDuplicate.position() + 4);
            if (1835365473 == i4) {
                break;
            }
            i3++;
        }
        if (j2 != -1) {
            byteBufferDuplicate.position(byteBufferDuplicate.position() + ((int) (j2 - ((long) byteBufferDuplicate.position()))));
            byteBufferDuplicate.position(byteBufferDuplicate.position() + 12);
            long j3 = ((long) byteBufferDuplicate.getInt()) & 4294967295L;
            for (int i5 = 0; i5 < j3; i5++) {
                int i6 = byteBufferDuplicate.getInt();
                long j4 = ((long) byteBufferDuplicate.getInt()) & 4294967295L;
                byteBufferDuplicate.getInt();
                if (1164798569 == i6 || 1701669481 == i6) {
                    byteBufferDuplicate.position((int) (j4 + j2));
                    Q.b bVar = new Q.b();
                    byteBufferDuplicate.order(ByteOrder.LITTLE_ENDIAN);
                    int iPosition = byteBufferDuplicate.position() + byteBufferDuplicate.getInt(byteBufferDuplicate.position());
                    bVar.f479d = byteBufferDuplicate;
                    bVar.f477a = iPosition;
                    int i7 = iPosition - byteBufferDuplicate.getInt(iPosition);
                    bVar.b = i7;
                    bVar.f478c = ((ByteBuffer) bVar.f479d).getShort(i7);
                    return bVar;
                }
            }
        }
        throw new IOException("Cannot read metadata.");
    }

    public static final ArrayList P(BufferedReader bufferedReader) throws IllegalAccessException, IOException, InvocationTargetException {
        ArrayList arrayList = new ArrayList();
        try {
            for (String str : new X0.a(new Q0.b(bufferedReader))) {
                T0.c.e(str, "it");
                arrayList.add(str);
            }
            bufferedReader.close();
            return arrayList;
        } catch (Throwable th) {
            try {
                throw th;
            } catch (Throwable th2) {
                j(bufferedReader, th);
                throw th2;
            }
        }
    }

    public static final void Q(View view, a0.g gVar) {
        T0.c.e(view, "<this>");
        view.setTag(R.id.view_tree_saved_state_registry_owner, gVar);
    }

    public static final void R(View view, v vVar) {
        T0.c.e(view, "<this>");
        view.setTag(R.id.view_tree_on_back_pressed_dispatcher_owner, vVar);
    }

    public static void W(ViewGroup viewGroup, boolean z2) {
        if (Build.VERSION.SDK_INT >= 29) {
            p005d0.v.b(viewGroup, z2);
        } else if (f556c) {
            try {
                p005d0.v.b(viewGroup, z2);
            } catch (NoSuchMethodError unused) {
                f556c = false;
            }
        }
    }

    public static int X(Context context, int i2) {
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(android.R.style.Animation.Activity, new int[]{i2});
        int resourceId = typedArrayObtainStyledAttributes.getResourceId(0, -1);
        typedArrayObtainStyledAttributes.recycle();
        return resourceId;
    }

    public static void e(String str) {
        if (str.length() > 127) {
            str = str.substring(0, 127);
        }
        Trace.beginSection(str);
    }

    public static BigInteger f(BigInteger bigInteger, BigInteger bigInteger2, int i2) {
        boolean z2 = bigInteger2.signum() < 0;
        BigInteger bigIntegerMultiply = bigInteger.multiply(bigInteger2.abs());
        boolean zTestBit = bigIntegerMultiply.testBit(i2 - 1);
        BigInteger bigIntegerShiftRight = bigIntegerMultiply.shiftRight(i2);
        if (zTestBit) {
            bigIntegerShiftRight = bigIntegerShiftRight.add(f1.a.b);
        }
        return z2 ? bigIntegerShiftRight.negate() : bigIntegerShiftRight;
    }

    public static byte[] i(byte[] bArr) {
        if (bArr == null) {
            return null;
        }
        return (byte[]) bArr.clone();
    }

    public static final void j(BufferedReader bufferedReader, Throwable th) throws IllegalAccessException, IOException, InvocationTargetException {
        if (th == null) {
            bufferedReader.close();
            return;
        }
        try {
            bufferedReader.close();
        } catch (Throwable th2) {
            if (th != th2) {
                Integer num = O0.a.f538a;
                if (num == null || num.intValue() >= 19) {
                    th.addSuppressed(th2);
                    return;
                }
                Method method = N0.a.f536a;
                if (method != null) {
                    method.invoke(th, th2);
                }
            }
        }
    }

    public static int k(X x2, AbstractC0058z abstractC0058z, View view, View view2, L l2, boolean z2) {
        if (l2.v() == 0 || x2.b() == 0 || view == null || view2 == null) {
            return 0;
        }
        if (!z2) {
            return Math.abs(L.H(view) - L.H(view2)) + 1;
        }
        return Math.min(abstractC0058z.l(), abstractC0058z.b(view2) - abstractC0058z.e(view));
    }

    public static int l(X x2, AbstractC0058z abstractC0058z, View view, View view2, L l2, boolean z2, boolean z3) {
        if (l2.v() == 0 || x2.b() == 0 || view == null || view2 == null) {
            return 0;
        }
        int iMax = z3 ? Math.max(0, (x2.b() - Math.max(L.H(view), L.H(view2))) - 1) : Math.max(0, Math.min(L.H(view), L.H(view2)));
        if (z2) {
            return Math.round((iMax * (Math.abs(abstractC0058z.b(view2) - abstractC0058z.e(view)) / (Math.abs(L.H(view) - L.H(view2)) + 1))) + (abstractC0058z.k() - abstractC0058z.e(view)));
        }
        return iMax;
    }

    public static int m(X x2, AbstractC0058z abstractC0058z, View view, View view2, L l2, boolean z2) {
        if (l2.v() == 0 || x2.b() == 0 || view == null || view2 == null) {
            return 0;
        }
        if (!z2) {
            return x2.b();
        }
        return (int) (((abstractC0058z.b(view2) - abstractC0058z.e(view)) / (Math.abs(L.H(view) - L.H(view2)) + 1)) * x2.b());
    }

    public static q n(Context context) {
        ProviderInfo providerInfo;
        H.f fVar;
        ApplicationInfo applicationInfo;
        F0.e cVar = Build.VERSION.SDK_INT >= 28 ? new androidx.emoji2.text.c(15) : new F0.e(15);
        PackageManager packageManager = context.getPackageManager();
        A.a.k(packageManager, "Package manager required to locate emoji font provider");
        Iterator<ResolveInfo> it = packageManager.queryIntentContentProviders(new Intent("androidx.content.action.LOAD_EMOJI_FONT"), 0).iterator();
        while (true) {
            if (!it.hasNext()) {
                providerInfo = null;
                break;
            }
            providerInfo = it.next().providerInfo;
            if (providerInfo != null && (applicationInfo = providerInfo.applicationInfo) != null && (applicationInfo.flags & 1) == 1) {
                break;
            }
        }
        if (providerInfo == null) {
            fVar = null;
        } else {
            try {
                String str = providerInfo.authority;
                String str2 = providerInfo.packageName;
                Signature[] signatureArrD = cVar.d(packageManager, str2);
                ArrayList arrayList = new ArrayList();
                for (Signature signature : signatureArrD) {
                    arrayList.add(signature.toByteArray());
                }
                fVar = new H.f(str, str2, "emojicompat-emoji-font", Collections.singletonList(arrayList));
            } catch (PackageManager.NameNotFoundException e2) {
                Log.wtf("emoji2.text.DefaultEmojiConfig", e2);
                fVar = null;
            }
        }
        if (fVar == null) {
            return null;
        }
        return new q(new p(context, fVar));
    }

    public static void o(int i2, int[] iArr, int[] iArr2) {
        int i3 = 0;
        long j2 = 0;
        int i4 = 0;
        int i5 = 0;
        while (i2 > 0) {
            if (i3 < Math.min(30, i2)) {
                j2 |= (((long) iArr[i4]) & 4294967295L) << i3;
                i3 += 32;
                i4++;
            }
            iArr2[i5] = ((int) j2) & 1073741823;
            j2 >>>= 30;
            i3 -= 30;
            i2 -= 30;
            i5++;
        }
    }

    public static int p(int i2, int i3, int[] iArr) {
        int i4 = i3 ^ iArr[0];
        for (int i5 = 1; i5 < i2; i5++) {
            i4 |= iArr[i5];
        }
        return (((i4 >>> 1) | (i4 & 1)) - 1) >> 31;
    }

    public static View q(View view, int i2) {
        if (!(view instanceof ViewGroup)) {
            return null;
        }
        ViewGroup viewGroup = (ViewGroup) view;
        int childCount = viewGroup.getChildCount();
        for (int i3 = 0; i3 < childCount; i3++) {
            View viewFindViewById = viewGroup.getChildAt(i3).findViewById(i2);
            if (viewFindViewById != null) {
                return viewFindViewById;
            }
        }
        return null;
    }

    public static int[] r(int i2, BigInteger bigInteger) {
        if (bigInteger.signum() < 0 || bigInteger.bitLength() > i2) {
            throw new IllegalArgumentException();
        }
        int i3 = (i2 + 31) >> 5;
        int[] iArr = new int[i3];
        for (int i4 = 0; i4 < i3; i4++) {
            iArr[i4] = bigInteger.intValue();
            bigInteger = bigInteger.shiftRight(32);
        }
        return iArr;
    }

    public static Drawable s(Context context, int i2) {
        return M0.b().c(context, i2);
    }

    public static Set t() {
        try {
            Object objInvoke = Class.forName("android.text.EmojiConsistency").getMethod("getEmojiConsistencySet", null).invoke(null, null);
            if (objInvoke == null) {
                return Collections.emptySet();
            }
            Set set = (Set) objInvoke;
            Iterator it = set.iterator();
            while (it.hasNext()) {
                if (!(it.next() instanceof int[])) {
                    return Collections.emptySet();
                }
            }
            return set;
        } catch (Throwable unused) {
            return Collections.emptySet();
        }
    }

    public static final Class v(W0.a aVar) {
        T0.c.e(aVar, "<this>");
        Class clsA = ((T0.a) aVar).a();
        if (!clsA.isPrimitive()) {
            return clsA;
        }
        String name = clsA.getName();
        switch (name.hashCode()) {
            case -1325958191:
                return !name.equals("double") ? clsA : Double.class;
            case 104431:
                return !name.equals("int") ? clsA : Integer.class;
            case 3039496:
                return !name.equals("byte") ? clsA : Byte.class;
            case 3052374:
                return !name.equals("char") ? clsA : Character.class;
            case 3327612:
                return !name.equals("long") ? clsA : Long.class;
            case 3625364:
                return !name.equals("void") ? clsA : Void.class;
            case 64711720:
                return !name.equals("boolean") ? clsA : Boolean.class;
            case 97526364:
                return !name.equals("float") ? clsA : Float.class;
            case 109413500:
                return !name.equals("short") ? clsA : Short.class;
            default:
                return clsA;
        }
    }

    public static int z(byte[] bArr) {
        if (bArr == null) {
            return 0;
        }
        int length = bArr.length;
        int i2 = length + 1;
        while (true) {
            length--;
            if (length < 0) {
                return i2;
            }
            i2 = (i2 * 257) ^ bArr[length];
        }
    }

    public abstract void F(Throwable th);

    public abstract View G(int i2);

    public abstract boolean H();

    public abstract void I(n nVar);

    public void J(View view, int i2) {
    }

    public abstract void K(int i2);

    public abstract void L(View view, int i2, int i3);

    public abstract void M(View view, float f2, float f3);

    public abstract Object N(int i2, Intent intent);

    public abstract void S(boolean z2);

    public abstract void T(boolean z2);

    public void U(View view, float f2) {
        if (f557d) {
            try {
                x.b(view, f2);
                return;
            } catch (NoSuchMethodError unused) {
                f557d = false;
            }
        }
        view.setAlpha(f2);
    }

    public void V(View view, int i2) {
        if (!f) {
            try {
                Field declaredField = View.class.getDeclaredField("mViewFlags");
                f558e = declaredField;
                declaredField.setAccessible(true);
            } catch (NoSuchFieldException unused) {
                Log.i("ViewUtilsApi19", "fetchViewFlagsField: ");
            }
            f = true;
        }
        Field field = f558e;
        if (field != null) {
            try {
                f558e.setInt(view, i2 | (field.getInt(view) & (-13)));
            } catch (IllegalAccessException unused2) {
            }
        }
    }

    public abstract boolean Y(View view, int i2);

    public abstract int g(View view, int i2);

    public abstract int h(View view, int i2);

    public abstract InputFilter[] u(InputFilter[] inputFilterArr);

    public float w(View view) {
        if (f557d) {
            try {
                return x.a(view);
            } catch (NoSuchMethodError unused) {
                f557d = false;
            }
        }
        return view.getAlpha();
    }

    public int x(View view) {
        return 0;
    }

    public int y() {
        return 0;
    }
}
