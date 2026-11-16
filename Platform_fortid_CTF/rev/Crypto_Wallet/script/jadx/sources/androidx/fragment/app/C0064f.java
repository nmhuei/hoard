package androidx.fragment.app;

import android.animation.Animator;
import android.animation.AnimatorInflater;
import android.content.Context;
import android.content.res.Resources;
import android.view.ViewGroup;
import android.view.animation.Animation;
import android.view.animation.AnimationUtils;
import com.fortid.cryptowallet.R;

/* JADX INFO: renamed from: androidx.fragment.app.f, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0064f extends AbstractC0065g {

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public boolean f1352c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public boolean f1353d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public B.i f1354e;

    /* JADX WARN: Code duplicated, block: B:18:0x0027  */
    /* JADX WARN: Code duplicated, block: B:80:0x00e5 A[Catch: RuntimeException -> 0x00eb, TRY_LEAVE, TryCatch #2 {RuntimeException -> 0x00eb, blocks: (B:78:0x00df, B:80:0x00e5), top: B:91:0x00df }] */
    public final B.i j(Context context) {
        int i2;
        B.i iVar;
        Animator animatorLoadAnimator;
        int iX;
        if (this.f1353d) {
            return this.f1354e;
        }
        Q q2 = (Q) this.f1355a;
        boolean z2 = q2.f1311a == 2;
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = q2.f1312c;
        C0074p c0074p = abstractComponentCallbacksC0075q.f1392H;
        int i3 = c0074p == null ? 0 : c0074p.f;
        if (this.f1352c) {
            if (z2) {
                if (c0074p == null) {
                    i2 = 0;
                } else {
                    i2 = c0074p.f1379d;
                }
            } else if (c0074p == null) {
                i2 = 0;
            } else {
                i2 = c0074p.f1380e;
            }
        } else if (z2) {
            if (c0074p == null) {
                i2 = 0;
            } else {
                i2 = c0074p.b;
            }
        } else if (c0074p == null) {
            i2 = 0;
        } else {
            i2 = c0074p.f1378c;
        }
        abstractComponentCallbacksC0075q.F(0, 0, 0, 0);
        ViewGroup viewGroup = abstractComponentCallbacksC0075q.f1389D;
        B.i iVar2 = null;
        if (viewGroup != null && viewGroup.getTag(R.id.visible_removing_fragment_view_tag) != null) {
            abstractComponentCallbacksC0075q.f1389D.setTag(R.id.visible_removing_fragment_view_tag, null);
        }
        ViewGroup viewGroup2 = abstractComponentCallbacksC0075q.f1389D;
        if (viewGroup2 == null || viewGroup2.getLayoutTransition() == null) {
            if (i2 == 0 && i3 != 0) {
                if (i3 == 4097) {
                    iX = z2 ? R.animator.fragment_open_enter : R.animator.fragment_open_exit;
                } else if (i3 == 8194) {
                    iX = z2 ? R.animator.fragment_close_enter : R.animator.fragment_close_exit;
                } else if (i3 == 8197) {
                    iX = z2 ? P.e.X(context, android.R.attr.activityCloseEnterAnimation) : P.e.X(context, android.R.attr.activityCloseExitAnimation);
                } else if (i3 == 4099) {
                    iX = z2 ? R.animator.fragment_fade_enter : R.animator.fragment_fade_exit;
                } else if (i3 != 4100) {
                    iX = -1;
                } else {
                    iX = z2 ? P.e.X(context, android.R.attr.activityOpenEnterAnimation) : P.e.X(context, android.R.attr.activityOpenExitAnimation);
                }
                i2 = iX;
            }
            if (i2 != 0) {
                boolean zEquals = "anim".equals(context.getResources().getResourceTypeName(i2));
                if (zEquals) {
                    try {
                        Animation animationLoadAnimation = AnimationUtils.loadAnimation(context, i2);
                        if (animationLoadAnimation != null) {
                            iVar = new B.i(animationLoadAnimation);
                            iVar2 = iVar;
                        }
                    } catch (Resources.NotFoundException e2) {
                        throw e2;
                    } catch (RuntimeException unused) {
                        try {
                            animatorLoadAnimator = AnimatorInflater.loadAnimator(context, i2);
                            if (animatorLoadAnimator != null) {
                                iVar = new B.i(animatorLoadAnimator);
                                iVar2 = iVar;
                            }
                        } catch (RuntimeException e3) {
                            if (zEquals) {
                                throw e3;
                            }
                            Animation animationLoadAnimation2 = AnimationUtils.loadAnimation(context, i2);
                            if (animationLoadAnimation2 != null) {
                                iVar2 = new B.i(animationLoadAnimation2);
                            }
                        }
                    }
                } else {
                    animatorLoadAnimator = AnimatorInflater.loadAnimator(context, i2);
                    if (animatorLoadAnimator != null) {
                        iVar = new B.i(animatorLoadAnimator);
                        iVar2 = iVar;
                    }
                }
            }
        }
        this.f1354e = iVar2;
        this.f1353d = true;
        return iVar2;
    }
}
