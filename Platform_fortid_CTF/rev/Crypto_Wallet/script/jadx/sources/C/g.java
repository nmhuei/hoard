package C;

import K.C0014f;
import K.InterfaceC0011c;
import K.InterfaceC0013e;
import K.J;
import L.p;
import android.content.ClipData;
import android.content.Context;
import android.net.Uri;
import android.os.Bundle;
import android.os.SystemClock;
import android.text.TextUtils;
import android.util.Log;
import android.view.ContentInfo;
import android.view.MenuItem;
import android.view.View;
import android.view.accessibility.AccessibilityNodeInfo;
import android.widget.EditText;
import android.widget.TextView;
import androidx.appcompat.widget.ActionMenuView;
import androidx.emoji2.text.n;
import androidx.emoji2.text.u;
import androidx.fragment.app.C0076s;
import androidx.fragment.app.Q;
import androidx.fragment.app.z;
import androidx.profileinstaller.ProfileInstallReceiver;
import com.google.android.material.behavior.SwipeDismissBehavior;
import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.io.Serializable;
import java.util.ArrayList;
import java.util.Iterator;
import java.util.WeakHashMap;
import java.util.concurrent.CopyOnWriteArrayList;
import java.util.concurrent.LinkedBlockingDeque;
import java.util.concurrent.ThreadPoolExecutor;
import java.util.concurrent.TimeUnit;
import p011i.E;
import p011i.RunnableC0111e;
import p011i.m;
import p011i.o;
import p011i.x;
import p013j.C0132k;
import p013j.G0;
import p013j.InterfaceC0138n;
import p013j.W0;
import p013j.Z;

/* JADX INFO: loaded from: classes.dex */
public class g implements InterfaceC0011c, InterfaceC0013e, X.f, androidx.emoji2.text.h, n, G.c, G0, x, p011i.k, Z, p {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f50a;
    public Object b;

    public /* synthetic */ g(int i2) {
        this.f50a = i2;
    }

    public static g B(boolean z2, int i2, int i3, int i4, int i5) {
        return new g(5, AccessibilityNodeInfo.CollectionItemInfo.obtain(i2, i3, i4, i5, false, z2));
    }

    public void A() {
        ((C0076s) this.b).f1429j.J();
    }

    public boolean C(int i2, int i3, Bundle bundle) {
        return false;
    }

    public void D(int i2) throws IOException {
        if (i2 < 128) {
            ((ByteArrayOutputStream) this.b).write(i2);
            return;
        }
        int i3 = 5;
        byte[] bArr = new byte[5];
        while (true) {
            int i4 = i3 - 1;
            bArr[i4] = (byte) i2;
            i2 >>>= 8;
            if (i2 == 0) {
                int i5 = i3 - 2;
                bArr[i5] = (byte) ((5 - i4) | 128);
                ((ByteArrayOutputStream) this.b).write(bArr, i5, 6 - i4);
                return;
            }
            i3 = i4;
        }
    }

    @Override // p011i.x
    public void a(m mVar, boolean z2) {
        if (mVar instanceof E) {
            ((E) mVar).f2455z.k().c(false);
        }
        x xVar = ((C0132k) this.b).f2738e;
        if (xVar != null) {
            xVar.a(mVar, z2);
        }
    }

    @Override // K.InterfaceC0011c
    public void b(Bundle bundle) {
        ((ContentInfo.Builder) this.b).setExtras(bundle);
    }

    @Override // androidx.emoji2.text.n
    public boolean c(CharSequence charSequence, int i2, int i3, u uVar) {
        if (!TextUtils.equals(charSequence.subSequence(i2, i3), (String) this.b)) {
            return true;
        }
        uVar.f1223c = (uVar.f1223c & 3) | 4;
        return false;
    }

    @Override // p013j.Z
    public void d(int i2) {
    }

    @Override // K.InterfaceC0011c
    public void e(Uri uri) {
        ((ContentInfo.Builder) this.b).setLinkUri(uri);
    }

    @Override // K.InterfaceC0013e
    public int f() {
        return ((ContentInfo) this.b).getSource();
    }

    @Override // p011i.k
    public void g(m mVar) {
        W0 w1 = ((ActionMenuView) this.b).f1062u;
        if (w1 != null) {
            w1.g(mVar);
        }
    }

    @Override // androidx.emoji2.text.n
    public Object h() {
        return this;
    }

    @Override // K.InterfaceC0013e
    public ClipData i() {
        return ((ContentInfo) this.b).getClip();
    }

    @Override // p013j.G0
    public void j(m mVar, o oVar) {
        p011i.g gVar = (p011i.g) this.b;
        gVar.f.removeCallbacksAndMessages(null);
        ArrayList arrayList = gVar.f2480h;
        int size = arrayList.size();
        int i2 = 0;
        while (true) {
            if (i2 >= size) {
                i2 = -1;
                break;
            } else if (mVar == ((p011i.f) arrayList.get(i2)).b) {
                break;
            } else {
                i2++;
            }
        }
        if (i2 == -1) {
            return;
        }
        int i3 = i2 + 1;
        gVar.f.postAtTime(new RunnableC0111e(this, i3 < arrayList.size() ? (p011i.f) arrayList.get(i3) : null, oVar, mVar), mVar, SystemClock.uptimeMillis() + 200);
    }

    @Override // L.p
    public boolean k(View view) {
        SwipeDismissBehavior swipeDismissBehavior = (SwipeDismissBehavior) this.b;
        if (!swipeDismissBehavior.r(view)) {
            return false;
        }
        WeakHashMap weakHashMap = J.f401a;
        boolean z2 = view.getLayoutDirection() == 1;
        int i2 = swipeDismissBehavior.f1651e;
        view.offsetLeftAndRight((!(i2 == 0 && z2) && (i2 != 1 || z2)) ? view.getWidth() : -view.getWidth());
        view.setAlpha(0.0f);
        H0.e eVar = swipeDismissBehavior.b;
        if (eVar != null) {
            eVar.a(view);
        }
        return true;
    }

    @Override // p011i.x
    public boolean l(m mVar) {
        C0132k c0132k = (C0132k) this.b;
        if (mVar == c0132k.f2736c) {
            return false;
        }
        ((E) mVar).f2454A.getClass();
        c0132k.getClass();
        x xVar = c0132k.f2738e;
        if (xVar != null) {
            return xVar.l(mVar);
        }
        return false;
    }

    @Override // K.InterfaceC0011c
    public C0014f m() {
        return new C0014f(new g(((ContentInfo.Builder) this.b).build()));
    }

    @Override // X.f
    public void n(int i2, Serializable serializable) {
        String str;
        switch (i2) {
            case 1:
                str = "RESULT_INSTALL_SUCCESS";
                break;
            case 2:
                str = "RESULT_ALREADY_INSTALLED";
                break;
            case 3:
                str = "RESULT_UNSUPPORTED_ART_VERSION";
                break;
            case 4:
                str = "RESULT_NOT_WRITABLE";
                break;
            case 5:
                str = "RESULT_DESIRED_FORMAT_UNSUPPORTED";
                break;
            case 6:
                str = "RESULT_BASELINE_PROFILE_NOT_FOUND";
                break;
            case 7:
                str = "RESULT_IO_EXCEPTION";
                break;
            case 8:
                str = "RESULT_PARSE_EXCEPTION";
                break;
            case 9:
            default:
                str = "";
                break;
            case 10:
                str = "RESULT_INSTALL_SKIP_FILE_SUCCESS";
                break;
            case 11:
                str = "RESULT_DELETE_SKIP_FILE_SUCCESS";
                break;
        }
        if (i2 == 6 || i2 == 7 || i2 == 8) {
            Log.e("ProfileInstaller", str, (Throwable) serializable);
        } else {
            Log.d("ProfileInstaller", str);
        }
        ((ProfileInstallReceiver) this.b).setResultCode(i2);
    }

    @Override // p011i.k
    public boolean o(m mVar, MenuItem menuItem) {
        InterfaceC0138n interfaceC0138n = ((ActionMenuView) this.b).f1067z;
        if (interfaceC0138n != null) {
            Iterator it = ((CopyOnWriteArrayList) ((W0) interfaceC0138n).f2676a.f1082G.f460c).iterator();
            while (it.hasNext()) {
                if (((z) it.next()).f1442a.o()) {
                    return true;
                }
            }
        }
        return false;
    }

    @Override // p013j.G0
    public void p(m mVar, o oVar) {
        ((p011i.g) this.b).f.removeCallbacksAndMessages(mVar);
    }

    @Override // G.c
    public void q() {
        ((Q) this.b).a();
    }

    @Override // K.InterfaceC0013e
    public int r() {
        return ((ContentInfo) this.b).getFlags();
    }

    @Override // p013j.Z
    public void s(int i2, float f) {
    }

    @Override // androidx.emoji2.text.h
    public void t(final P.e eVar) {
        final ThreadPoolExecutor threadPoolExecutor = new ThreadPoolExecutor(0, 1, 15L, TimeUnit.SECONDS, new LinkedBlockingDeque(), new androidx.emoji2.text.a("EmojiCompatInitializer"));
        threadPoolExecutor.allowCoreThreadTimeOut(true);
        threadPoolExecutor.execute(new Runnable() { // from class: androidx.emoji2.text.j
            @Override // java.lang.Runnable
            public final void run() {
                C.g gVar = this.f1205a;
                P.e eVar2 = eVar;
                ThreadPoolExecutor threadPoolExecutor2 = threadPoolExecutor;
                gVar.getClass();
                try {
                    q qVarN = P.e.n((Context) gVar.b);
                    if (qVarN == null) {
                        throw new RuntimeException("EmojiCompat font provider not available on this device.");
                    }
                    p pVar = (p) ((h) qVarN.b);
                    synchronized (pVar.f1214d) {
                        pVar.f = threadPoolExecutor2;
                    }
                    ((h) qVarN.b).t(new k(eVar2, threadPoolExecutor2));
                } catch (Throwable th) {
                    eVar2.F(th);
                    threadPoolExecutor2.shutdown();
                }
            }
        });
    }

    public String toString() {
        switch (this.f50a) {
            case 4:
                return "ContentInfoCompat{" + ((ContentInfo) this.b) + "}";
            default:
                return super.toString();
        }
    }

    @Override // X.f
    public void u() {
        Log.d("ProfileInstaller", "DIAGNOSTIC_PROFILE_IS_COMPRESSED");
    }

    @Override // K.InterfaceC0013e
    public ContentInfo v() {
        return (ContentInfo) this.b;
    }

    @Override // p013j.Z
    public void w(int i2) {
    }

    @Override // K.InterfaceC0011c
    public void x(int i2) {
        ((ContentInfo.Builder) this.b).setFlags(i2);
    }

    public L.g y(int i2) {
        return null;
    }

    public L.g z(int i2) {
        return null;
    }

    public /* synthetic */ g(int i2, Object obj) {
        this.f50a = i2;
        this.b = obj;
    }

    public g(TextView textView) {
        this.f50a = 11;
        this.b = new R.g(textView);
    }

    public g(EditText editText) {
        this.f50a = 10;
        this.b = new B.i(editText);
    }

    public g() {
        this.f50a = 6;
        this.b = new L.h(this);
    }

    public g(Context context) {
        this.f50a = 15;
        this.b = context.getApplicationContext();
    }

    public g(ContentInfo contentInfo) {
        this.f50a = 4;
        contentInfo.getClass();
        this.b = C0.e.g(contentInfo);
    }

    public g(ClipData clipData, int i2) {
        this.f50a = 3;
        this.b = C0.e.e(clipData, i2);
    }
}
