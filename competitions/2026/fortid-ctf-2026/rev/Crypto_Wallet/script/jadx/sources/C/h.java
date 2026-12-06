package C;

import B.l;
import H.o;
import H.p;
import Z.i0;
import android.content.Context;
import android.content.res.Resources;
import android.graphics.Typeface;
import android.os.Build;
import android.os.Handler;
import android.os.Looper;
import android.os.Trace;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Objects;
import java.util.concurrent.ExecutionException;
import java.util.concurrent.ThreadPoolExecutor;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.TimeoutException;

/* JADX INFO: loaded from: classes.dex */
public abstract class h {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static final A.a f51a;
    public static final i0 b;

    static {
        P.e.e("TypefaceCompat static init");
        int i2 = Build.VERSION.SDK_INT;
        if (i2 >= 29) {
            f51a = new k();
        } else if (i2 >= 28) {
            f51a = new j();
        } else {
            f51a = new i();
        }
        b = new i0(16);
        Trace.endSection();
    }

    /* JADX WARN: Code duplicated, block: B:14:0x0030  */
    public static Typeface a(Context context, B.e eVar, Resources resources, int i2, String str, int i3, int i4, B.b bVar, boolean z2) {
        Typeface typefaceU;
        Typeface typefaceCreate;
        List listUnmodifiableList;
        int i5 = 1;
        int i6 = 0;
        int i7 = -3;
        if (eVar instanceof B.h) {
            B.h hVar = (B.h) eVar;
            String str2 = hVar.f22e;
            typefaceU = null;
            if (str2 == null || str2.isEmpty()) {
                typefaceCreate = null;
            } else {
                typefaceCreate = Typeface.create(str2, 0);
                Typeface typefaceCreate2 = Typeface.create(Typeface.DEFAULT, 0);
                if (typefaceCreate == null || typefaceCreate.equals(typefaceCreate2)) {
                    typefaceCreate = null;
                }
            }
            if (typefaceCreate != null) {
                if (bVar != null) {
                    new Handler(Looper.getMainLooper()).post(new l(bVar, i6, typefaceCreate));
                }
                return typefaceCreate;
            }
            boolean z3 = !z2 ? bVar != null : hVar.f21d != 0;
            int i8 = z2 ? hVar.f20c : -1;
            Handler handler = new Handler(Looper.getMainLooper());
            g gVar = new g(i6);
            gVar.b = bVar;
            H.f fVar = hVar.b;
            if (fVar != null) {
                Object[] objArr = {hVar.f19a, fVar};
                ArrayList arrayList = new ArrayList(2);
                for (int i9 = 0; i9 < 2; i9++) {
                    Object obj = objArr[i9];
                    Objects.requireNonNull(obj);
                    arrayList.add(obj);
                }
                listUnmodifiableList = Collections.unmodifiableList(arrayList);
            } else {
                Object[] objArr2 = {hVar.f19a};
                ArrayList arrayList2 = new ArrayList(1);
                Object obj2 = objArr2[0];
                Objects.requireNonNull(obj2);
                arrayList2.add(obj2);
                listUnmodifiableList = Collections.unmodifiableList(arrayList2);
            }
            List list = listUnmodifiableList;
            o oVar = new o(handler);
            B.i iVar = new B.i(gVar, i5, oVar);
            if (!z3) {
                String strA = H.j.a(list, i4);
                Typeface typeface = (Typeface) H.j.f203a.f(strA);
                if (typeface != null) {
                    oVar.execute(new H.a(gVar, 0, typeface));
                    typefaceU = typeface;
                } else {
                    H.h hVar2 = new H.h(i6, iVar);
                    synchronized (H.j.f204c) {
                        try {
                            p023o.j jVar = H.j.f205d;
                            ArrayList arrayList3 = (ArrayList) jVar.get(strA);
                            if (arrayList3 != null) {
                                arrayList3.add(hVar2);
                            } else {
                                ArrayList arrayList4 = new ArrayList();
                                arrayList4.add(hVar2);
                                jVar.put(strA, arrayList4);
                                H.g gVar2 = new H.g(strA, context, list, i4, 1);
                                ThreadPoolExecutor threadPoolExecutor = H.j.b;
                                H.h hVar3 = new H.h(i5, strA);
                                Handler handler2 = Looper.myLooper() == null ? new Handler(Looper.getMainLooper()) : new Handler();
                                p pVar = new p();
                                pVar.b = gVar2;
                                pVar.f214c = hVar3;
                                pVar.f215d = handler2;
                                threadPoolExecutor.execute(pVar);
                            }
                        } catch (Throwable th) {
                            throw th;
                        }
                    }
                }
            } else {
                if (list.size() > 1) {
                    throw new IllegalArgumentException("Fallbacks with blocking fetches are not supported for performance reasons");
                }
                H.f fVar2 = (H.f) list.get(0);
                i0 i0Var = H.j.f203a;
                ArrayList arrayList5 = new ArrayList(1);
                Object obj3 = new Object[]{fVar2}[0];
                Objects.requireNonNull(obj3);
                arrayList5.add(obj3);
                String strA2 = H.j.a(Collections.unmodifiableList(arrayList5), i4);
                Typeface typeface2 = (Typeface) H.j.f203a.f(strA2);
                if (typeface2 != null) {
                    oVar.execute(new H.a(gVar, 0, typeface2));
                    typefaceU = typeface2;
                } else if (i8 == -1) {
                    ArrayList arrayList6 = new ArrayList(1);
                    Object obj4 = new Object[]{fVar2}[0];
                    Objects.requireNonNull(obj4);
                    arrayList6.add(obj4);
                    H.i iVarB = H.j.b(strA2, context, Collections.unmodifiableList(arrayList6), i4);
                    iVar.G(iVarB);
                    typefaceU = iVarB.f202a;
                } else {
                    try {
                        try {
                            H.i iVar2 = (H.i) H.j.b.submit(new H.g(strA2, context, fVar2, i4, 0)).get(i8, TimeUnit.MILLISECONDS);
                            iVar.G(iVar2);
                            typefaceU = iVar2.f202a;
                        } catch (InterruptedException e2) {
                            throw e2;
                        } catch (ExecutionException e3) {
                            throw new RuntimeException(e3);
                        } catch (TimeoutException unused) {
                            throw new InterruptedException("timeout");
                        }
                    } catch (InterruptedException unused2) {
                        ((o) iVar.f24c).execute(new H.b((g) iVar.b, i7, i6));
                    }
                }
            }
        } else {
            typefaceU = f51a.u(context, (B.f) eVar, resources, i4);
            if (bVar != null) {
                if (typefaceU != null) {
                    new Handler(Looper.getMainLooper()).post(new l(bVar, i6, typefaceU));
                } else {
                    bVar.a(-3);
                }
            }
        }
        if (typefaceU != null) {
            b.j(b(resources, i2, str, i3, i4), typefaceU);
        }
        return typefaceU;
    }

    public static String b(Resources resources, int i2, String str, int i3, int i4) {
        return resources.getResourcePackageName(i2) + '-' + str + '-' + i3 + '-' + i2 + '-' + i4;
    }
}
