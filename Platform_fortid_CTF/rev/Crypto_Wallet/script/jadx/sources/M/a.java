package M;

import C.g;
import I0.l;
import K.C0012d;
import K.InterfaceC0011c;
import K.J;
import android.content.ClipData;
import android.content.ClipDescription;
import android.os.Build;
import android.os.Bundle;
import android.util.Log;
import android.view.inputmethod.InputConnection;
import android.view.inputmethod.InputConnectionWrapper;
import android.view.inputmethod.InputContentInfo;
import p013j.C0155w;

/* JADX INFO: loaded from: classes.dex */
public final class a extends InputConnectionWrapper {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ l f500a;

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public a(InputConnection inputConnection, l lVar) {
        super(inputConnection, false);
        this.f500a = lVar;
    }

    @Override // android.view.inputmethod.InputConnectionWrapper, android.view.inputmethod.InputConnection
    public final boolean commitContent(InputContentInfo inputContentInfo, int i2, Bundle bundle) {
        g gVar;
        Bundle bundle2;
        InterfaceC0011c gVar2;
        if (inputContentInfo == null) {
            gVar = null;
        } else {
            gVar = new g(8, new g(7, inputContentInfo));
        }
        l lVar = this.f500a;
        if ((i2 & 1) != 0) {
            try {
                ((InputContentInfo) ((g) gVar.b).b).requestPermission();
                InputContentInfo inputContentInfo2 = (InputContentInfo) ((g) gVar.b).b;
                bundle2 = bundle == null ? new Bundle() : new Bundle(bundle);
                bundle2.putParcelable("androidx.core.view.extra.INPUT_CONTENT_INFO", inputContentInfo2);
            } catch (Exception e2) {
                Log.w("InputConnectionCompat", "Can't insert content from IME; requestPermission() failed", e2);
            }
        } else {
            bundle2 = bundle;
        }
        ClipDescription description = ((InputContentInfo) ((g) gVar.b).b).getDescription();
        g gVar3 = (g) gVar.b;
        ClipData clipData = new ClipData(description, new ClipData.Item(((InputContentInfo) gVar3.b).getContentUri()));
        if (Build.VERSION.SDK_INT >= 31) {
            gVar2 = new g(clipData, 2);
        } else {
            C0012d c0012d = new C0012d();
            c0012d.b = clipData;
            c0012d.f441c = 2;
            gVar2 = c0012d;
        }
        gVar2.e(((InputContentInfo) gVar3.b).getLinkUri());
        gVar2.b(bundle2);
        if (J.h((C0155w) lVar.f312a, gVar2.m()) == null) {
            return true;
        }
        return super.commitContent(inputContentInfo, i2, bundle);
    }
}
