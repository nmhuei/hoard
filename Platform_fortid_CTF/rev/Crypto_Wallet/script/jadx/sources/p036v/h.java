package p036v;

import android.view.ViewGroup;
import java.util.Arrays;
import java.util.HashMap;

/* JADX INFO: loaded from: classes.dex */
public final class h {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f3375a;
    public final k b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final j f3376c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final i f3377d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final l f3378e;
    public HashMap f;

    public h() {
        k kVar = new k();
        kVar.f3440a = 0;
        kVar.b = 0;
        kVar.f3441c = 1.0f;
        kVar.f3442d = Float.NaN;
        this.b = kVar;
        j jVar = new j();
        jVar.f3437a = -1;
        jVar.b = -1;
        jVar.f3438c = Float.NaN;
        jVar.f3439d = Float.NaN;
        this.f3376c = jVar;
        i iVar = new i();
        iVar.f3405a = false;
        iVar.f3410d = -1;
        iVar.f3412e = -1;
        iVar.f = -1.0f;
        iVar.g = -1;
        iVar.f3415h = -1;
        iVar.f3417i = -1;
        iVar.f3419j = -1;
        iVar.f3420k = -1;
        iVar.f3421l = -1;
        iVar.f3422m = -1;
        iVar.f3423n = -1;
        iVar.f3424o = -1;
        iVar.f3425p = -1;
        iVar.f3426q = -1;
        iVar.f3427r = -1;
        iVar.f3428s = -1;
        iVar.f3429t = 0.5f;
        iVar.f3430u = 0.5f;
        iVar.f3431v = null;
        iVar.f3432w = -1;
        iVar.f3433x = 0;
        iVar.f3434y = 0.0f;
        iVar.f3435z = -1;
        iVar.f3380A = -1;
        iVar.f3381B = -1;
        iVar.f3382C = -1;
        iVar.f3383D = -1;
        iVar.f3384E = -1;
        iVar.F = -1;
        iVar.f3385G = -1;
        iVar.f3386H = -1;
        iVar.f3387I = -1;
        iVar.f3388J = -1;
        iVar.f3389K = -1;
        iVar.f3390L = -1;
        iVar.f3391M = -1;
        iVar.f3392N = -1;
        iVar.f3393O = -1.0f;
        iVar.f3394P = -1.0f;
        iVar.f3395Q = 0;
        iVar.f3396R = 0;
        iVar.f3397S = 0;
        iVar.f3398T = 0;
        iVar.f3399U = -1;
        iVar.f3400V = -1;
        iVar.f3401W = -1;
        iVar.f3402X = -1;
        iVar.f3403Y = 1.0f;
        iVar.f3404Z = 1.0f;
        iVar.f3406a0 = -1;
        iVar.f3407b0 = 0;
        iVar.f3409c0 = -1;
        iVar.g0 = false;
        iVar.f3416h0 = false;
        iVar.f3418i0 = true;
        this.f3377d = iVar;
        l lVar = new l();
        lVar.f3444a = 0.0f;
        lVar.b = 0.0f;
        lVar.f3445c = 0.0f;
        lVar.f3446d = 1.0f;
        lVar.f3447e = 1.0f;
        lVar.f = Float.NaN;
        lVar.g = Float.NaN;
        lVar.f3448h = 0.0f;
        lVar.f3449i = 0.0f;
        lVar.f3450j = 0.0f;
        lVar.f3451k = false;
        lVar.f3452l = 0.0f;
        this.f3378e = lVar;
        this.f = new HashMap();
    }

    public final void a(e eVar) {
        i iVar = this.f3377d;
        eVar.f3339d = iVar.g;
        eVar.f3341e = iVar.f3415h;
        eVar.f = iVar.f3417i;
        eVar.g = iVar.f3419j;
        eVar.f3344h = iVar.f3420k;
        eVar.f3346i = iVar.f3421l;
        eVar.f3348j = iVar.f3422m;
        eVar.f3350k = iVar.f3423n;
        eVar.f3352l = iVar.f3424o;
        eVar.f3356p = iVar.f3425p;
        eVar.f3357q = iVar.f3426q;
        eVar.f3358r = iVar.f3427r;
        eVar.f3359s = iVar.f3428s;
        ((ViewGroup.MarginLayoutParams) eVar).leftMargin = iVar.f3382C;
        ((ViewGroup.MarginLayoutParams) eVar).rightMargin = iVar.f3383D;
        ((ViewGroup.MarginLayoutParams) eVar).topMargin = iVar.f3384E;
        ((ViewGroup.MarginLayoutParams) eVar).bottomMargin = iVar.F;
        eVar.f3364x = iVar.f3392N;
        eVar.f3365y = iVar.f3391M;
        eVar.f3361u = iVar.f3388J;
        eVar.f3363w = iVar.f3390L;
        eVar.f3366z = iVar.f3429t;
        eVar.f3309A = iVar.f3430u;
        eVar.f3353m = iVar.f3432w;
        eVar.f3354n = iVar.f3433x;
        eVar.f3355o = iVar.f3434y;
        eVar.f3310B = iVar.f3431v;
        eVar.f3323P = iVar.f3435z;
        eVar.f3324Q = iVar.f3380A;
        eVar.f3313E = iVar.f3393O;
        eVar.f3312D = iVar.f3394P;
        eVar.f3314G = iVar.f3396R;
        eVar.F = iVar.f3395Q;
        eVar.f3326S = iVar.g0;
        eVar.f3327T = iVar.f3416h0;
        eVar.f3315H = iVar.f3397S;
        eVar.f3316I = iVar.f3398T;
        eVar.f3319L = iVar.f3399U;
        eVar.f3320M = iVar.f3400V;
        eVar.f3317J = iVar.f3401W;
        eVar.f3318K = iVar.f3402X;
        eVar.f3321N = iVar.f3403Y;
        eVar.f3322O = iVar.f3404Z;
        eVar.f3325R = iVar.f3381B;
        eVar.f3337c = iVar.f;
        eVar.f3334a = iVar.f3410d;
        eVar.b = iVar.f3412e;
        ((ViewGroup.MarginLayoutParams) eVar).width = iVar.b;
        ((ViewGroup.MarginLayoutParams) eVar).height = iVar.f3408c;
        String str = iVar.f3414f0;
        if (str != null) {
            eVar.f3328U = str;
        }
        eVar.setMarginStart(iVar.f3386H);
        eVar.setMarginEnd(iVar.f3385G);
        eVar.a();
    }

    public final Object clone() {
        h hVar = new h();
        i iVar = hVar.f3377d;
        iVar.getClass();
        i iVar2 = this.f3377d;
        iVar.f3405a = iVar2.f3405a;
        iVar.b = iVar2.b;
        iVar.f3408c = iVar2.f3408c;
        iVar.f3410d = iVar2.f3410d;
        iVar.f3412e = iVar2.f3412e;
        iVar.f = iVar2.f;
        iVar.g = iVar2.g;
        iVar.f3415h = iVar2.f3415h;
        iVar.f3417i = iVar2.f3417i;
        iVar.f3419j = iVar2.f3419j;
        iVar.f3420k = iVar2.f3420k;
        iVar.f3421l = iVar2.f3421l;
        iVar.f3422m = iVar2.f3422m;
        iVar.f3423n = iVar2.f3423n;
        iVar.f3424o = iVar2.f3424o;
        iVar.f3425p = iVar2.f3425p;
        iVar.f3426q = iVar2.f3426q;
        iVar.f3427r = iVar2.f3427r;
        iVar.f3428s = iVar2.f3428s;
        iVar.f3429t = iVar2.f3429t;
        iVar.f3430u = iVar2.f3430u;
        iVar.f3431v = iVar2.f3431v;
        iVar.f3432w = iVar2.f3432w;
        iVar.f3433x = iVar2.f3433x;
        iVar.f3434y = iVar2.f3434y;
        iVar.f3435z = iVar2.f3435z;
        iVar.f3380A = iVar2.f3380A;
        iVar.f3381B = iVar2.f3381B;
        iVar.f3382C = iVar2.f3382C;
        iVar.f3383D = iVar2.f3383D;
        iVar.f3384E = iVar2.f3384E;
        iVar.F = iVar2.F;
        iVar.f3385G = iVar2.f3385G;
        iVar.f3386H = iVar2.f3386H;
        iVar.f3387I = iVar2.f3387I;
        iVar.f3388J = iVar2.f3388J;
        iVar.f3389K = iVar2.f3389K;
        iVar.f3390L = iVar2.f3390L;
        iVar.f3391M = iVar2.f3391M;
        iVar.f3392N = iVar2.f3392N;
        iVar.f3393O = iVar2.f3393O;
        iVar.f3394P = iVar2.f3394P;
        iVar.f3395Q = iVar2.f3395Q;
        iVar.f3396R = iVar2.f3396R;
        iVar.f3397S = iVar2.f3397S;
        iVar.f3398T = iVar2.f3398T;
        iVar.f3399U = iVar2.f3399U;
        iVar.f3400V = iVar2.f3400V;
        iVar.f3401W = iVar2.f3401W;
        iVar.f3402X = iVar2.f3402X;
        iVar.f3403Y = iVar2.f3403Y;
        iVar.f3404Z = iVar2.f3404Z;
        iVar.f3406a0 = iVar2.f3406a0;
        iVar.f3407b0 = iVar2.f3407b0;
        iVar.f3409c0 = iVar2.f3409c0;
        iVar.f3414f0 = iVar2.f3414f0;
        int[] iArr = iVar2.f3411d0;
        if (iArr != null) {
            iVar.f3411d0 = Arrays.copyOf(iArr, iArr.length);
        } else {
            iVar.f3411d0 = null;
        }
        iVar.f3413e0 = iVar2.f3413e0;
        iVar.g0 = iVar2.g0;
        iVar.f3416h0 = iVar2.f3416h0;
        iVar.f3418i0 = iVar2.f3418i0;
        j jVar = hVar.f3376c;
        jVar.getClass();
        j jVar2 = this.f3376c;
        jVar2.getClass();
        jVar.f3437a = jVar2.f3437a;
        jVar.b = jVar2.b;
        jVar.f3439d = jVar2.f3439d;
        jVar.f3438c = jVar2.f3438c;
        k kVar = hVar.b;
        k kVar2 = this.b;
        kVar.f3440a = kVar2.f3440a;
        kVar.f3441c = kVar2.f3441c;
        kVar.f3442d = kVar2.f3442d;
        kVar.b = kVar2.b;
        l lVar = hVar.f3378e;
        lVar.getClass();
        l lVar2 = this.f3378e;
        lVar2.getClass();
        lVar.f3444a = lVar2.f3444a;
        lVar.b = lVar2.b;
        lVar.f3445c = lVar2.f3445c;
        lVar.f3446d = lVar2.f3446d;
        lVar.f3447e = lVar2.f3447e;
        lVar.f = lVar2.f;
        lVar.g = lVar2.g;
        lVar.f3448h = lVar2.f3448h;
        lVar.f3449i = lVar2.f3449i;
        lVar.f3450j = lVar2.f3450j;
        lVar.f3451k = lVar2.f3451k;
        lVar.f3452l = lVar2.f3452l;
        hVar.f3375a = this.f3375a;
        return hVar;
    }
}
