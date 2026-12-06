using System;
using System.Collections.Concurrent;
using System.Collections.Generic;
using System.Diagnostics;
using System.Globalization;
using System.IO;
using System.Net;
using System.Net.Http;
using System.Net.Http.Headers;
using System.Reflection;
using System.Runtime.CompilerServices;
using System.Runtime.InteropServices;
using System.Runtime.Versioning;
using System.Security.Claims;
using System.Security.Cryptography;
using System.Security.Principal;
using System.Text;
using System.Text.Json;
using System.Text.RegularExpressions;
using System.Threading;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Authentication;
using Microsoft.AspNetCore.Authentication.Cookies;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Builder;
using Microsoft.AspNetCore.Hosting;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Routing;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Net.Http.Headers;

[assembly: CompilationRelaxations(8)]
[assembly: RuntimeCompatibility(WrapNonExceptionThrows = true)]
[assembly: Debuggable(/*Could not decode attribute arguments.*/)]
[assembly: TargetFramework(".NETCoreApp,Version=v10.0", FrameworkDisplayName = ".NET 10.0")]
[assembly: AssemblyCompany("Login-page")]
[assembly: AssemblyConfiguration("Release")]
[assembly: AssemblyFileVersion("1.0.0.0")]
[assembly: AssemblyInformationalVersion("1.0.0+538cff083d8cc2b4f55dc299ae4b9ba0b05f3335")]
[assembly: AssemblyProduct("Login-page")]
[assembly: AssemblyTitle("Login-page")]
[assembly: AssemblyVersion("1.0.0.0")]
[module: RefSafetyRules(11)]
public class Program
{
	[StructLayout((LayoutKind)3)]
	[CompilerGenerated]
	private struct <<<Main>$>g__SignInAs|0_2>d : IAsyncStateMachine
	{
		public int <>1__state;

		public AsyncTaskMethodBuilder<IResult> <>t__builder;

		public string role;

		public HttpContext ctx;

		private string <name>5__2;

		private TaskAwaiter <>u__1;

		private void MoveNext()
		{
			//IL_00be: Unknown result type (might be due to invalid IL or missing references)
			//IL_00c3: Unknown result type (might be due to invalid IL or missing references)
			//IL_00cb: Unknown result type (might be due to invalid IL or missing references)
			//IL_0042: Unknown result type (might be due to invalid IL or missing references)
			//IL_004c: Expected O, but got Unknown
			//IL_0058: Unknown result type (might be due to invalid IL or missing references)
			//IL_0062: Expected O, but got Unknown
			//IL_0069: Unknown result type (might be due to invalid IL or missing references)
			//IL_006f: Expected O, but got Unknown
			//IL_0070: Unknown result type (might be due to invalid IL or missing references)
			//IL_0077: Expected O, but got Unknown
			//IL_0089: Unknown result type (might be due to invalid IL or missing references)
			//IL_008e: Unknown result type (might be due to invalid IL or missing references)
			//IL_00a3: Unknown result type (might be due to invalid IL or missing references)
			//IL_00a5: Unknown result type (might be due to invalid IL or missing references)
			int num = <>1__state;
			IResult result;
			try
			{
				TaskAwaiter val4;
				if (num != 0)
				{
					<name>5__2 = ((role == "admin") ? "admin" : "victim");
					List<Claim> obj = new List<Claim>();
					obj.Add(new Claim("http://schemas.xmlsoap.org/ws/2005/05/identity/claims/name", <name>5__2));
					obj.Add(new Claim("http://schemas.microsoft.com/ws/2008/06/identity/claims/role", role));
					List<Claim> val = obj;
					ClaimsIdentity val2 = new ClaimsIdentity((global::System.Collections.Generic.IEnumerable<Claim>)val, "Cookies");
					ClaimsPrincipal val3 = new ClaimsPrincipal((IIdentity)(object)val2);
					val4 = AuthenticationHttpContextExtensions.SignInAsync(ctx, "Cookies", val3).GetAwaiter();
					if (!((TaskAwaiter)(ref val4)).IsCompleted)
					{
						num = (<>1__state = 0);
						<>u__1 = val4;
						<>t__builder.AwaitUnsafeOnCompleted<TaskAwaiter, <<<Main>$>g__SignInAs|0_2>d>(ref val4, ref this);
						return;
					}
				}
				else
				{
					val4 = <>u__1;
					<>u__1 = default(TaskAwaiter);
					num = (<>1__state = -1);
				}
				((TaskAwaiter)(ref val4)).GetResult();
				result = Results.Text("signed in as " + <name>5__2, (string)null, (Encoding)null, (int?)null);
			}
			catch (global::System.Exception exception)
			{
				<>1__state = -2;
				<name>5__2 = null;
				<>t__builder.SetException(exception);
				return;
			}
			<>1__state = -2;
			<name>5__2 = null;
			<>t__builder.SetResult(result);
		}

		[DebuggerHidden]
		private void SetStateMachine(IAsyncStateMachine stateMachine)
		{
			<>t__builder.SetStateMachine(stateMachine);
		}
	}

	[Serializable]
	[CompilerGenerated]
	private sealed class <>c
	{
		[StructLayout((LayoutKind)3)]
		private struct <<<Main>$>b__0_4>d : IAsyncStateMachine
		{
			public int <>1__state;

			public AsyncTaskMethodBuilder<IResult> <>t__builder;

			public HttpContext ctx;

			private TaskAwaiter<IFormCollection> <>u__1;

			private TaskAwaiter<IResult> <>u__2;

			private void MoveNext()
			{
				//IL_005e: Unknown result type (might be due to invalid IL or missing references)
				//IL_0063: Unknown result type (might be due to invalid IL or missing references)
				//IL_006a: Unknown result type (might be due to invalid IL or missing references)
				//IL_0091: Unknown result type (might be due to invalid IL or missing references)
				//IL_0096: Unknown result type (might be due to invalid IL or missing references)
				//IL_00c3: Unknown result type (might be due to invalid IL or missing references)
				//IL_00c8: Unknown result type (might be due to invalid IL or missing references)
				//IL_00d0: Unknown result type (might be due to invalid IL or missing references)
				//IL_001e: Unknown result type (might be due to invalid IL or missing references)
				//IL_0024: Unknown result type (might be due to invalid IL or missing references)
				//IL_002b: Unknown result type (might be due to invalid IL or missing references)
				//IL_0030: Unknown result type (might be due to invalid IL or missing references)
				//IL_00ab: Unknown result type (might be due to invalid IL or missing references)
				//IL_00ad: Unknown result type (might be due to invalid IL or missing references)
				//IL_0044: Unknown result type (might be due to invalid IL or missing references)
				//IL_0045: Unknown result type (might be due to invalid IL or missing references)
				int num = <>1__state;
				IResult result3;
				try
				{
					TaskAwaiter<IResult> val;
					TaskAwaiter<IFormCollection> val2;
					if (num != 0)
					{
						if (num == 1)
						{
							val = <>u__2;
							<>u__2 = default(TaskAwaiter<IResult>);
							num = (<>1__state = -1);
							goto IL_00df;
						}
						val2 = ctx.Request.ReadFormAsync(default(CancellationToken)).GetAwaiter();
						if (!val2.IsCompleted)
						{
							num = (<>1__state = 0);
							<>u__1 = val2;
							<>t__builder.AwaitUnsafeOnCompleted<TaskAwaiter<IFormCollection>, <<<Main>$>b__0_4>d>(ref val2, ref this);
							return;
						}
					}
					else
					{
						val2 = <>u__1;
						<>u__1 = default(TaskAwaiter<IFormCollection>);
						num = (<>1__state = -1);
					}
					IFormCollection result = val2.GetResult();
					val = SignInAs(ctx, "user").GetAwaiter();
					if (!val.IsCompleted)
					{
						num = (<>1__state = 1);
						<>u__2 = val;
						<>t__builder.AwaitUnsafeOnCompleted<TaskAwaiter<IResult>, <<<Main>$>b__0_4>d>(ref val, ref this);
						return;
					}
					goto IL_00df;
					IL_00df:
					IResult result2 = val.GetResult();
					result3 = result2;
				}
				catch (global::System.Exception exception)
				{
					<>1__state = -2;
					<>t__builder.SetException(exception);
					return;
				}
				<>1__state = -2;
				<>t__builder.SetResult(result3);
				[AsyncStateMachine(typeof(<<<Main>$>g__SignInAs|0_2>d))]
				[CompilerGenerated]
				static async global::System.Threading.Tasks.Task<IResult> SignInAs(HttpContext ctx, string role)
				{
					//IL_0002: Unknown result type (might be due to invalid IL or missing references)
					//IL_0007: Unknown result type (might be due to invalid IL or missing references)
					string name = ((role == "admin") ? "admin" : "victim");
					List<Claim> obj = new List<Claim>();
					obj.Add(new Claim("http://schemas.xmlsoap.org/ws/2005/05/identity/claims/name", name));
					obj.Add(new Claim("http://schemas.microsoft.com/ws/2008/06/identity/claims/role", role));
					List<Claim> val3 = obj;
					ClaimsIdentity val4 = new ClaimsIdentity((global::System.Collections.Generic.IEnumerable<Claim>)val3, "Cookies");
					ClaimsPrincipal val5 = new ClaimsPrincipal((IIdentity)(object)val4);
					await AuthenticationHttpContextExtensions.SignInAsync(ctx, "Cookies", val5);
					return Results.Text("signed in as " + name, (string)null, (Encoding)null, (int?)null);
				}
			}

			[DebuggerHidden]
			private void SetStateMachine(IAsyncStateMachine stateMachine)
			{
				<>t__builder.SetStateMachine(stateMachine);
			}
		}

		[StructLayout((LayoutKind)3)]
		private struct <<<Main>$>b__0_5>d : IAsyncStateMachine
		{
			public int <>1__state;

			public AsyncTaskMethodBuilder <>t__builder;

			public HttpContext ctx;

			private TaskAwaiter <>u__1;

			private void MoveNext()
			{
				//IL_004a: Unknown result type (might be due to invalid IL or missing references)
				//IL_004f: Unknown result type (might be due to invalid IL or missing references)
				//IL_0056: Unknown result type (might be due to invalid IL or missing references)
				//IL_001a: Unknown result type (might be due to invalid IL or missing references)
				//IL_001f: Unknown result type (might be due to invalid IL or missing references)
				//IL_0033: Unknown result type (might be due to invalid IL or missing references)
				//IL_0034: Unknown result type (might be due to invalid IL or missing references)
				int num = <>1__state;
				try
				{
					TaskAwaiter val;
					if (num != 0)
					{
						val = AuthenticationHttpContextExtensions.SignOutAsync(ctx, "Cookies").GetAwaiter();
						if (!((TaskAwaiter)(ref val)).IsCompleted)
						{
							num = (<>1__state = 0);
							<>u__1 = val;
							((AsyncTaskMethodBuilder)(ref <>t__builder)).AwaitUnsafeOnCompleted<TaskAwaiter, <<<Main>$>b__0_5>d>(ref val, ref this);
							return;
						}
					}
					else
					{
						val = <>u__1;
						<>u__1 = default(TaskAwaiter);
						num = (<>1__state = -1);
					}
					((TaskAwaiter)(ref val)).GetResult();
				}
				catch (global::System.Exception exception)
				{
					<>1__state = -2;
					((AsyncTaskMethodBuilder)(ref <>t__builder)).SetException(exception);
					return;
				}
				<>1__state = -2;
				((AsyncTaskMethodBuilder)(ref <>t__builder)).SetResult();
			}

			[DebuggerHidden]
			private void SetStateMachine(IAsyncStateMachine stateMachine)
			{
				((AsyncTaskMethodBuilder)(ref <>t__builder)).SetStateMachine(stateMachine);
			}
		}

		public static readonly <>c <>9 = new <>c();

		public static Action<CookieAuthenticationOptions> <>9__0_0;

		public static Action<AuthorizationPolicyBuilder> <>9__0_19;

		public static Action<AuthorizationOptions> <>9__0_1;

		public static Func<HttpContext, global::System.Threading.Tasks.Task<IResult>> <>9__0_4;

		public static RequestDelegate <>9__0_5;

		public static Func<HttpContext, IResult> <>9__0_6;

		internal void <<Main>$>b__0_0(CookieAuthenticationOptions options)
		{
			//IL_0006: Unknown result type (might be due to invalid IL or missing references)
			//IL_0016: Unknown result type (might be due to invalid IL or missing references)
			options.LoginPath = PathString.op_Implicit("/login");
			options.LogoutPath = PathString.op_Implicit("/logout");
			options.ReturnUrlParameter = "ReturnUrl";
			options.Cookie.HttpOnly = true;
			options.Cookie.SameSite = (SameSiteMode)1;
		}

		internal void <<Main>$>b__0_1(AuthorizationOptions o)
		{
			o.AddPolicy("AdminOnly", (Action<AuthorizationPolicyBuilder>)delegate(AuthorizationPolicyBuilder p)
			{
				p.RequireClaim("http://schemas.microsoft.com/ws/2008/06/identity/claims/role", new string[1] { "admin" });
			});
		}

		internal void <<Main>$>b__0_19(AuthorizationPolicyBuilder p)
		{
			p.RequireClaim("http://schemas.microsoft.com/ws/2008/06/identity/claims/role", new string[1] { "admin" });
		}

		[AsyncStateMachine(typeof(<<<Main>$>b__0_4>d))]
		internal async global::System.Threading.Tasks.Task<IResult> <<Main>$>b__0_4(HttpContext ctx)
		{
			//IL_0002: Unknown result type (might be due to invalid IL or missing references)
			//IL_0007: Unknown result type (might be due to invalid IL or missing references)
			await ctx.Request.ReadFormAsync(default(CancellationToken));
			return await <<Main>$>g__SignInAs|0_2(ctx, "user");
		}

		[AsyncStateMachine(typeof(<<<Main>$>b__0_5>d))]
		internal global::System.Threading.Tasks.Task <<Main>$>b__0_5(HttpContext ctx)
		{
			//IL_0002: Unknown result type (might be due to invalid IL or missing references)
			//IL_0007: Unknown result type (might be due to invalid IL or missing references)
			<<<Main>$>b__0_5>d <<<Main>$>b__0_5>d = default(<<<Main>$>b__0_5>d);
			<<<Main>$>b__0_5>d.<>t__builder = AsyncTaskMethodBuilder.Create();
			<<<Main>$>b__0_5>d.ctx = ctx;
			<<<Main>$>b__0_5>d.<>1__state = -1;
			((AsyncTaskMethodBuilder)(ref <<<Main>$>b__0_5>d.<>t__builder)).Start<<<<Main>$>b__0_5>d>(ref <<<Main>$>b__0_5>d);
			return ((AsyncTaskMethodBuilder)(ref <<<Main>$>b__0_5>d.<>t__builder)).Task;
		}

		internal IResult <<Main>$>b__0_6(HttpContext ctx)
		{
			ClaimsPrincipal user = ctx.User;
			if (user != null)
			{
				IIdentity identity = user.Identity;
				if (((identity != null) ? new bool?(identity.IsAuthenticated) : ((bool?)null)) == true)
				{
					string text = ctx.User.Identity.Name ?? "?";
					Claim obj = ctx.User.FindFirst("http://schemas.microsoft.com/ws/2008/06/identity/claims/role");
					string text2 = ((obj != null) ? obj.Value : null) ?? "user";
					return Results.Text(text + ":" + text2, (string)null, (Encoding)null, (int?)null);
				}
			}
			return Results.Text("anonymous", (string)null, (Encoding)null, (int?)null);
		}
	}

	[CompilerGenerated]
	private sealed class <>c__DisplayClass0_0
	{
		[StructLayout((LayoutKind)3)]
		private struct <<<Main>$>b__15>d : IAsyncStateMachine
		{
			public int <>1__state;

			public AsyncTaskMethodBuilder<IResult> <>t__builder;

			public HttpContext ctx;

			public <>c__DisplayClass0_0 <>4__this;

			private StreamReader <reader>5__2;

			private TaskAwaiter<string> <>u__1;

			private void MoveNext()
			{
				//IL_0022: Unknown result type (might be due to invalid IL or missing references)
				//IL_002c: Expected O, but got Unknown
				//IL_0070: Unknown result type (might be due to invalid IL or missing references)
				//IL_0075: Unknown result type (might be due to invalid IL or missing references)
				//IL_007d: Unknown result type (might be due to invalid IL or missing references)
				//IL_003b: Unknown result type (might be due to invalid IL or missing references)
				//IL_0040: Unknown result type (might be due to invalid IL or missing references)
				//IL_0055: Unknown result type (might be due to invalid IL or missing references)
				//IL_0057: Unknown result type (might be due to invalid IL or missing references)
				//IL_00bd: Unknown result type (might be due to invalid IL or missing references)
				//IL_00c2: Unknown result type (might be due to invalid IL or missing references)
				int num = <>1__state;
				<>c__DisplayClass0_0 <>c__DisplayClass0_ = <>4__this;
				IResult result2;
				try
				{
					if (num != 0)
					{
						<reader>5__2 = new StreamReader(ctx.Request.Body);
					}
					try
					{
						TaskAwaiter<string> val;
						if (num != 0)
						{
							val = ((TextReader)<reader>5__2).ReadToEndAsync().GetAwaiter();
							if (!val.IsCompleted)
							{
								num = (<>1__state = 0);
								<>u__1 = val;
								<>t__builder.AwaitUnsafeOnCompleted<TaskAwaiter<string>, <<<Main>$>b__15>d>(ref val, ref this);
								return;
							}
						}
						else
						{
							val = <>u__1;
							<>u__1 = default(TaskAwaiter<string>);
							num = (<>1__state = -1);
						}
						string result = val.GetResult();
						string text = result.Trim();
						string text2 = (string.IsNullOrEmpty(text) ? ((object)ctx.Request.Query["url"]/*cast due to .constrained prefix*/).ToString() : text);
						if (string.IsNullOrEmpty(text2))
						{
							result2 = Results.BadRequest<string>("missing url");
						}
						else if (text2.Length > 2048)
						{
							result2 = Results.BadRequest<string>("url too long");
						}
						else if (text2.Contains('\r') || text2.Contains('\n') || text2.Contains('#'))
						{
							result2 = Results.BadRequest<string>("invalid url");
						}
						else
						{
							if (!text2.StartsWith('/'))
							{
								text2 = "/" + text2;
							}
							if (text2.StartsWith("//", (StringComparison)4))
							{
								result2 = Results.BadRequest<string>("same-origin path required");
							}
							else
							{
								<>c__DisplayClass0_.submitQueue.Enqueue(text2);
								result2 = Results.Text("queued", (string)null, (Encoding)null, (int?)null);
							}
						}
					}
					finally
					{
						if (num < 0 && <reader>5__2 != null)
						{
							((global::System.IDisposable)<reader>5__2).Dispose();
						}
					}
				}
				catch (global::System.Exception exception)
				{
					<>1__state = -2;
					<reader>5__2 = null;
					<>t__builder.SetException(exception);
					return;
				}
				<>1__state = -2;
				<reader>5__2 = null;
				<>t__builder.SetResult(result2);
			}

			[DebuggerHidden]
			private void SetStateMachine(IAsyncStateMachine stateMachine)
			{
				<>t__builder.SetStateMachine(stateMachine);
			}
		}

		[StructLayout((LayoutKind)3)]
		private struct <<<Main>$>b__17>d : IAsyncStateMachine
		{
			public int <>1__state;

			public AsyncTaskMethodBuilder<IResult> <>t__builder;

			public HttpContext ctx;

			public <>c__DisplayClass0_0 <>4__this;

			private HttpClient <http>5__2;

			private HttpResponseMessage <resp>5__3;

			private TaskAwaiter<HttpResponseMessage> <>u__1;

			private TaskAwaiter<string> <>u__2;

			private void MoveNext()
			{
				//IL_002a: Unknown result type (might be due to invalid IL or missing references)
				//IL_002f: Unknown result type (might be due to invalid IL or missing references)
				//IL_0054: Unknown result type (might be due to invalid IL or missing references)
				//IL_0059: Unknown result type (might be due to invalid IL or missing references)
				//IL_019c: Unknown result type (might be due to invalid IL or missing references)
				//IL_01a1: Unknown result type (might be due to invalid IL or missing references)
				//IL_01a9: Unknown result type (might be due to invalid IL or missing references)
				//IL_0167: Unknown result type (might be due to invalid IL or missing references)
				//IL_016c: Unknown result type (might be due to invalid IL or missing references)
				//IL_0181: Unknown result type (might be due to invalid IL or missing references)
				//IL_0183: Unknown result type (might be due to invalid IL or missing references)
				//IL_0213: Unknown result type (might be due to invalid IL or missing references)
				//IL_0218: Unknown result type (might be due to invalid IL or missing references)
				//IL_0220: Unknown result type (might be due to invalid IL or missing references)
				//IL_01de: Unknown result type (might be due to invalid IL or missing references)
				//IL_01e3: Unknown result type (might be due to invalid IL or missing references)
				//IL_0125: Unknown result type (might be due to invalid IL or missing references)
				//IL_012a: Unknown result type (might be due to invalid IL or missing references)
				//IL_0133: Expected O, but got Unknown
				//IL_0136: Unknown result type (might be due to invalid IL or missing references)
				//IL_013b: Unknown result type (might be due to invalid IL or missing references)
				//IL_013e: Unknown result type (might be due to invalid IL or missing references)
				//IL_014d: Expected O, but got Unknown
				//IL_01f8: Unknown result type (might be due to invalid IL or missing references)
				//IL_01fa: Unknown result type (might be due to invalid IL or missing references)
				int num = <>1__state;
				<>c__DisplayClass0_0 <>c__DisplayClass0_ = <>4__this;
				IResult result;
				try
				{
					if ((uint)num <= 1u)
					{
						goto IL_014e;
					}
					string text = ((object)ctx.Request.Query["target"]/*cast due to .constrained prefix*/).ToString();
					string text2 = ((object)ctx.Request.Query["cap"]/*cast due to .constrained prefix*/).ToString();
					Uri val = default(Uri);
					if (string.IsNullOrEmpty(text))
					{
						result = Results.BadRequest<string>("missing target");
					}
					else if (string.IsNullOrEmpty(text2))
					{
						result = Results.BadRequest<string>("missing capability");
					}
					else if (!Uri.TryCreate(text, (UriKind)1, ref val))
					{
						result = Results.BadRequest<string>("invalid target url");
					}
					else if (val.Scheme != "http" && val.Scheme != "https")
					{
						result = Results.BadRequest<string>("invalid scheme");
					}
					else if (!<<Main>$>g__IsLoopbackHost|0_16(val.Host))
					{
						result = Results.BadRequest<string>("only loopback targets allowed");
					}
					else
					{
						if (<>c__DisplayClass0_.<<Main>$>g__TryReadCapability|13(text2, out Capability _, out string error))
						{
							HttpClientHandler val2 = new HttpClientHandler
							{
								AllowAutoRedirect = false
							};
							<http>5__2 = new HttpClient((HttpMessageHandler)(object)val2)
							{
								Timeout = TimeSpan.FromSeconds(5L)
							};
							goto IL_014e;
						}
						result = Results.BadRequest<string>(error);
					}
					goto end_IL_000e;
					IL_014e:
					try
					{
						_ = 1;
						try
						{
							TaskAwaiter<HttpResponseMessage> val3;
							if (num != 0)
							{
								if (num == 1)
								{
									goto IL_01ca;
								}
								val3 = <http>5__2.GetAsync(val).GetAwaiter();
								if (!val3.IsCompleted)
								{
									num = (<>1__state = 0);
									<>u__1 = val3;
									<>t__builder.AwaitUnsafeOnCompleted<TaskAwaiter<HttpResponseMessage>, <<<Main>$>b__17>d>(ref val3, ref this);
									return;
								}
							}
							else
							{
								val3 = <>u__1;
								<>u__1 = default(TaskAwaiter<HttpResponseMessage>);
								num = (<>1__state = -1);
							}
							HttpResponseMessage result2 = val3.GetResult();
							<resp>5__3 = result2;
							goto IL_01ca;
							IL_01ca:
							try
							{
								TaskAwaiter<string> val4;
								if (num != 1)
								{
									val4 = <resp>5__3.Content.ReadAsStringAsync().GetAwaiter();
									if (!val4.IsCompleted)
									{
										num = (<>1__state = 1);
										<>u__2 = val4;
										<>t__builder.AwaitUnsafeOnCompleted<TaskAwaiter<string>, <<<Main>$>b__17>d>(ref val4, ref this);
										return;
									}
								}
								else
								{
									val4 = <>u__2;
									<>u__2 = default(TaskAwaiter<string>);
									num = (<>1__state = -1);
								}
								string result3 = val4.GetResult();
								string text3 = result3;
								result = Results.Text(text3, (string)null, (Encoding)null, (int?)null);
							}
							finally
							{
								if (num < 0 && <resp>5__3 != null)
								{
									((global::System.IDisposable)<resp>5__3).Dispose();
								}
							}
						}
						catch
						{
							result = Results.BadRequest<string>("fetch failed");
						}
					}
					finally
					{
						if (num < 0 && <http>5__2 != null)
						{
							((global::System.IDisposable)<http>5__2).Dispose();
						}
					}
					end_IL_000e:;
				}
				catch (global::System.Exception exception)
				{
					<>1__state = -2;
					<http>5__2 = null;
					<>t__builder.SetException(exception);
					return;
				}
				<>1__state = -2;
				<http>5__2 = null;
				<>t__builder.SetResult(result);
			}

			[DebuggerHidden]
			private void SetStateMachine(IAsyncStateMachine stateMachine)
			{
				<>t__builder.SetStateMachine(stateMachine);
			}
		}

		[StructLayout((LayoutKind)3)]
		private struct <<<Main>$>b__18>d : IAsyncStateMachine
		{
			public int <>1__state;

			public AsyncTaskMethodBuilder <>t__builder;

			public <>c__DisplayClass0_0 <>4__this;

			private <>c__DisplayClass0_1 <>8__1;

			private HttpClientHandler <handler>5__2;

			private TaskAwaiter <>u__1;

			private string <url>5__3;

			private JsonDocument <doc>5__4;

			private string <current>5__5;

			private string <origin>5__6;

			private TaskAwaiter<HttpResponseMessage> <>u__2;

			private TaskAwaiter<string> <>u__3;

			private int <hop>5__7;

			private Uri <curUri>5__8;

			private HttpClientHandler <crossHandler>5__9;

			private HttpClient <crossHttp>5__10;

			private void MoveNext()
			{
				//IL_006e: Unknown result type (might be due to invalid IL or missing references)
				//IL_0073: Unknown result type (might be due to invalid IL or missing references)
				//IL_007a: Unknown result type (might be due to invalid IL or missing references)
				//IL_0090: Unknown result type (might be due to invalid IL or missing references)
				//IL_0096: Expected O, but got Unknown
				//IL_0097: Unknown result type (might be due to invalid IL or missing references)
				//IL_009c: Unknown result type (might be due to invalid IL or missing references)
				//IL_00a3: Unknown result type (might be due to invalid IL or missing references)
				//IL_00aa: Unknown result type (might be due to invalid IL or missing references)
				//IL_00b6: Expected O, but got Unknown
				//IL_003b: Unknown result type (might be due to invalid IL or missing references)
				//IL_0040: Unknown result type (might be due to invalid IL or missing references)
				//IL_015a: Unknown result type (might be due to invalid IL or missing references)
				//IL_015f: Unknown result type (might be due to invalid IL or missing references)
				//IL_0167: Unknown result type (might be due to invalid IL or missing references)
				//IL_01c2: Unknown result type (might be due to invalid IL or missing references)
				//IL_01c7: Unknown result type (might be due to invalid IL or missing references)
				//IL_01cf: Unknown result type (might be due to invalid IL or missing references)
				//IL_022f: Unknown result type (might be due to invalid IL or missing references)
				//IL_0234: Unknown result type (might be due to invalid IL or missing references)
				//IL_023c: Unknown result type (might be due to invalid IL or missing references)
				//IL_02a7: Unknown result type (might be due to invalid IL or missing references)
				//IL_02ac: Unknown result type (might be due to invalid IL or missing references)
				//IL_02b4: Unknown result type (might be due to invalid IL or missing references)
				//IL_0054: Unknown result type (might be due to invalid IL or missing references)
				//IL_0055: Unknown result type (might be due to invalid IL or missing references)
				//IL_01fa: Unknown result type (might be due to invalid IL or missing references)
				//IL_01ff: Unknown result type (might be due to invalid IL or missing references)
				//IL_02d5: Unknown result type (might be due to invalid IL or missing references)
				//IL_02db: Unknown result type (might be due to invalid IL or missing references)
				//IL_018d: Unknown result type (might be due to invalid IL or missing references)
				//IL_0192: Unknown result type (might be due to invalid IL or missing references)
				//IL_0125: Unknown result type (might be due to invalid IL or missing references)
				//IL_012a: Unknown result type (might be due to invalid IL or missing references)
				//IL_00c9: Unknown result type (might be due to invalid IL or missing references)
				//IL_00ce: Unknown result type (might be due to invalid IL or missing references)
				//IL_00d1: Unknown result type (might be due to invalid IL or missing references)
				//IL_00e0: Expected O, but got Unknown
				//IL_0214: Unknown result type (might be due to invalid IL or missing references)
				//IL_0216: Unknown result type (might be due to invalid IL or missing references)
				//IL_0272: Unknown result type (might be due to invalid IL or missing references)
				//IL_0277: Unknown result type (might be due to invalid IL or missing references)
				//IL_01a7: Unknown result type (might be due to invalid IL or missing references)
				//IL_01a9: Unknown result type (might be due to invalid IL or missing references)
				//IL_013f: Unknown result type (might be due to invalid IL or missing references)
				//IL_0141: Unknown result type (might be due to invalid IL or missing references)
				//IL_028c: Unknown result type (might be due to invalid IL or missing references)
				//IL_028e: Unknown result type (might be due to invalid IL or missing references)
				//IL_02fc: Unknown result type (might be due to invalid IL or missing references)
				//IL_0301: Unknown result type (might be due to invalid IL or missing references)
				//IL_030a: Unknown result type (might be due to invalid IL or missing references)
				//IL_030f: Unknown result type (might be due to invalid IL or missing references)
				//IL_044b: Unknown result type (might be due to invalid IL or missing references)
				//IL_0450: Unknown result type (might be due to invalid IL or missing references)
				//IL_0458: Unknown result type (might be due to invalid IL or missing references)
				//IL_0416: Unknown result type (might be due to invalid IL or missing references)
				//IL_041b: Unknown result type (might be due to invalid IL or missing references)
				//IL_0430: Unknown result type (might be due to invalid IL or missing references)
				//IL_0432: Unknown result type (might be due to invalid IL or missing references)
				//IL_0582: Unknown result type (might be due to invalid IL or missing references)
				//IL_0587: Unknown result type (might be due to invalid IL or missing references)
				//IL_058a: Unknown result type (might be due to invalid IL or missing references)
				//IL_0599: Expected O, but got Unknown
				//IL_047e: Unknown result type (might be due to invalid IL or missing references)
				//IL_0485: Expected I4, but got Unknown
				//IL_05a5: Unknown result type (might be due to invalid IL or missing references)
				//IL_05ac: Expected O, but got Unknown
				//IL_061d: Unknown result type (might be due to invalid IL or missing references)
				//IL_0622: Unknown result type (might be due to invalid IL or missing references)
				//IL_062a: Unknown result type (might be due to invalid IL or missing references)
				//IL_05e8: Unknown result type (might be due to invalid IL or missing references)
				//IL_05ed: Unknown result type (might be due to invalid IL or missing references)
				//IL_03ce: Unknown result type (might be due to invalid IL or missing references)
				//IL_03d5: Expected O, but got Unknown
				//IL_0602: Unknown result type (might be due to invalid IL or missing references)
				//IL_0604: Unknown result type (might be due to invalid IL or missing references)
				//IL_0553: Unknown result type (might be due to invalid IL or missing references)
				//IL_0558: Unknown result type (might be due to invalid IL or missing references)
				//IL_0559: Unknown result type (might be due to invalid IL or missing references)
				//IL_0563: Expected O, but got Unknown
				//IL_0563: Unknown result type (might be due to invalid IL or missing references)
				//IL_056a: Unknown result type (might be due to invalid IL or missing references)
				//IL_0576: Expected O, but got Unknown
				int num = <>1__state;
				<>c__DisplayClass0_0 <>c__DisplayClass0_ = <>4__this;
				try
				{
					TaskAwaiter val;
					if (num != 0)
					{
						if ((uint)(num - 1) <= 5u)
						{
							goto IL_00b7;
						}
						<>8__1 = new <>c__DisplayClass0_1();
						<>8__1.CS$<>8__locals1 = <>c__DisplayClass0_;
						val = global::System.Threading.Tasks.Task.Delay(2000).GetAwaiter();
						if (!((TaskAwaiter)(ref val)).IsCompleted)
						{
							num = (<>1__state = 0);
							<>u__1 = val;
							((AsyncTaskMethodBuilder)(ref <>t__builder)).AwaitUnsafeOnCompleted<TaskAwaiter, <<<Main>$>b__18>d>(ref val, ref this);
							return;
						}
					}
					else
					{
						val = <>u__1;
						<>u__1 = default(TaskAwaiter);
						num = (<>1__state = -1);
					}
					((TaskAwaiter)(ref val)).GetResult();
					CookieContainer cookieContainer = new CookieContainer();
					<handler>5__2 = new HttpClientHandler
					{
						CookieContainer = cookieContainer,
						AllowAutoRedirect = false,
						UseCookies = true
					};
					goto IL_00b7;
					IL_00b7:
					try
					{
						if ((uint)(num - 1) > 5u)
						{
							<>8__1.http = new HttpClient((HttpMessageHandler)(object)<handler>5__2)
							{
								Timeout = TimeSpan.FromSeconds(8L)
							};
						}
						try
						{
							_ = num - 1;
							_ = 5;
							string text3 = default(string);
							HttpRequestMessage val9 = default(HttpRequestMessage);
							Uri val11 = default(Uri);
							Uri val12 = default(Uri);
							Uri val13 = default(Uri);
							HttpRequestMessage val14 = default(HttpRequestMessage);
							while (true)
							{
								try
								{
									TaskAwaiter val5;
									TaskAwaiter val4;
									TaskAwaiter<HttpResponseMessage> val3;
									TaskAwaiter<string> val2;
									HttpResponseMessage result;
									HttpResponseMessage val6;
									string result2;
									string text;
									switch (num)
									{
									default:
										if (!<>c__DisplayClass0_.submitQueue.TryDequeue(ref <url>5__3))
										{
											val5 = global::System.Threading.Tasks.Task.Delay(500).GetAwaiter();
											if (!((TaskAwaiter)(ref val5)).IsCompleted)
											{
												num = (<>1__state = 1);
												<>u__1 = val5;
												((AsyncTaskMethodBuilder)(ref <>t__builder)).AwaitUnsafeOnCompleted<TaskAwaiter, <<<Main>$>b__18>d>(ref val5, ref this);
												return;
											}
											goto IL_0176;
										}
										val4 = <>8__1.<<Main>$>g__EnsureLoggedIn|20().GetAwaiter();
										if (!((TaskAwaiter)(ref val4)).IsCompleted)
										{
											num = (<>1__state = 2);
											<>u__1 = val4;
											((AsyncTaskMethodBuilder)(ref <>t__builder)).AwaitUnsafeOnCompleted<TaskAwaiter, <<<Main>$>b__18>d>(ref val4, ref this);
											return;
										}
										goto IL_01de;
									case 1:
										val5 = <>u__1;
										<>u__1 = default(TaskAwaiter);
										num = (<>1__state = -1);
										goto IL_0176;
									case 2:
										val4 = <>u__1;
										<>u__1 = default(TaskAwaiter);
										num = (<>1__state = -1);
										goto IL_01de;
									case 3:
										val3 = <>u__2;
										<>u__2 = default(TaskAwaiter<HttpResponseMessage>);
										num = (<>1__state = -1);
										goto IL_024b;
									case 4:
										val2 = <>u__3;
										<>u__3 = default(TaskAwaiter<string>);
										num = (<>1__state = -1);
										goto IL_02c3;
									case 5:
									case 6:
										break;
										IL_024b:
										result = val3.GetResult();
										val6 = result;
										if (!val6.IsSuccessStatusCode)
										{
											continue;
										}
										val2 = val6.Content.ReadAsStringAsync().GetAwaiter();
										if (!val2.IsCompleted)
										{
											num = (<>1__state = 4);
											<>u__3 = val2;
											((AsyncTaskMethodBuilder)(ref <>t__builder)).AwaitUnsafeOnCompleted<TaskAwaiter<string>, <<<Main>$>b__18>d>(ref val2, ref this);
											return;
										}
										goto IL_02c3;
										IL_02c3:
										result2 = val2.GetResult();
										text = result2;
										<doc>5__4 = JsonDocument.Parse(text, default(JsonDocumentOptions));
										break;
										IL_0176:
										((TaskAwaiter)(ref val5)).GetResult();
										goto end_IL_00e8;
										IL_01de:
										((TaskAwaiter)(ref val4)).GetResult();
										val3 = <>8__1.http.GetAsync("http://127.0.0.1:5000/admin/hint-token").GetAwaiter();
										if (!val3.IsCompleted)
										{
											num = (<>1__state = 3);
											<>u__2 = val3;
											((AsyncTaskMethodBuilder)(ref <>t__builder)).AwaitUnsafeOnCompleted<TaskAwaiter<HttpResponseMessage>, <<<Main>$>b__18>d>(ref val3, ref this);
											return;
										}
										goto IL_024b;
									}
									try
									{
										if (num == 5)
										{
											goto IL_0400;
										}
										if (num == 6)
										{
											goto IL_0577;
										}
										JsonElement val7 = <doc>5__4.RootElement;
										val7 = ((JsonElement)(ref val7)).GetProperty("capability");
										string text2 = ((JsonElement)(ref val7)).GetString() ?? "";
										char c = (<url>5__3.Contains('?') ? '&' : '?');
										<current>5__5 = $"http://127.0.0.1:5000{<url>5__3}{c}cap={Uri.EscapeDataString(text2)}";
										text3 = <current>5__5;
										<origin>5__6 = "127.0.0.1:5000";
										<hop>5__7 = 0;
										goto IL_068a;
										IL_0400:
										HttpResponseMessage val10;
										try
										{
											TaskAwaiter<HttpResponseMessage> val8;
											if (num != 5)
											{
												val8 = <>8__1.http.SendAsync(val9).GetAwaiter();
												if (!val8.IsCompleted)
												{
													num = (<>1__state = 5);
													<>u__2 = val8;
													((AsyncTaskMethodBuilder)(ref <>t__builder)).AwaitUnsafeOnCompleted<TaskAwaiter<HttpResponseMessage>, <<<Main>$>b__18>d>(ref val8, ref this);
													break;
												}
											}
											else
											{
												val8 = <>u__2;
												<>u__2 = default(TaskAwaiter<HttpResponseMessage>);
												num = (<>1__state = -1);
											}
											HttpResponseMessage result3 = val8.GetResult();
											val10 = result3;
										}
										catch
										{
											goto end_IL_02e8;
										}
										int num2 = (int)val10.StatusCode;
										if (num2 >= 300 && num2 < 400 && val10.Headers.Location != null)
										{
											string originalString = val10.Headers.Location.OriginalString;
											string text4 = Regex.Replace(originalString, "(?i)%0[9ad]|[\\t\\r\\n]", "");
											if (text4.StartsWith("//", (StringComparison)4))
											{
												text4 = <curUri>5__8.Scheme + ":" + text4;
											}
											if (Uri.TryCreate(text4, (UriKind)1, ref val11))
											{
												val12 = val11;
												goto IL_0526;
											}
											if (Uri.TryCreate(<curUri>5__8, text4, ref val13))
											{
												val12 = val13;
												goto IL_0526;
											}
										}
										goto end_IL_02e8;
										IL_0577:
										try
										{
											if (num != 6)
											{
												<crossHttp>5__10 = new HttpClient((HttpMessageHandler)(object)<crossHandler>5__9)
												{
													Timeout = TimeSpan.FromSeconds(5L)
												};
											}
											try
											{
												if (num != 6)
												{
													val14 = new HttpRequestMessage(HttpMethod.Get, val12);
													((HttpHeaders)val14.Headers).TryAddWithoutValidation("Referer", text3);
													val14.Headers.UserAgent.ParseAdd("AdminBot/1.0");
												}
												try
												{
													TaskAwaiter<HttpResponseMessage> val15;
													if (num != 6)
													{
														val15 = <crossHttp>5__10.SendAsync(val14).GetAwaiter();
														if (!val15.IsCompleted)
														{
															num = (<>1__state = 6);
															<>u__2 = val15;
															((AsyncTaskMethodBuilder)(ref <>t__builder)).AwaitUnsafeOnCompleted<TaskAwaiter<HttpResponseMessage>, <<<Main>$>b__18>d>(ref val15, ref this);
															break;
														}
													}
													else
													{
														val15 = <>u__2;
														<>u__2 = default(TaskAwaiter<HttpResponseMessage>);
														num = (<>1__state = -1);
													}
													val15.GetResult();
												}
												catch
												{
												}
											}
											finally
											{
												if (num < 0 && <crossHttp>5__10 != null)
												{
													((global::System.IDisposable)<crossHttp>5__10).Dispose();
												}
											}
										}
										finally
										{
											if (num < 0 && <crossHandler>5__9 != null)
											{
												((global::System.IDisposable)<crossHandler>5__9).Dispose();
											}
										}
										goto end_IL_02e8;
										IL_068a:
										if (<hop>5__7 < 5 && Uri.TryCreate(<current>5__5, (UriKind)1, ref <curUri>5__8))
										{
											val9 = new HttpRequestMessage(HttpMethod.Get, <curUri>5__8);
											((HttpHeaders)val9.Headers).TryAddWithoutValidation("Referer", text3);
											val9.Headers.UserAgent.ParseAdd("AdminBot/1.0");
											goto IL_0400;
										}
										goto end_IL_02e8;
										IL_0526:
										text3 = <current>5__5;
										<current>5__5 = ((object)val12).ToString();
										if (val12.Authority != <origin>5__6)
										{
											<crossHandler>5__9 = new HttpClientHandler
											{
												CookieContainer = new CookieContainer(),
												AllowAutoRedirect = false,
												UseCookies = true
											};
											goto IL_0577;
										}
										<hop>5__7++;
										goto IL_068a;
										end_IL_02e8:;
									}
									finally
									{
										if (num < 0 && <doc>5__4 != null)
										{
											((global::System.IDisposable)<doc>5__4).Dispose();
										}
									}
									<url>5__3 = null;
									<doc>5__4 = null;
									<current>5__5 = null;
									<origin>5__6 = null;
									end_IL_00e8:;
								}
								catch
								{
								}
							}
						}
						finally
						{
							if (num < 0 && <>8__1.http != null)
							{
								((global::System.IDisposable)<>8__1.http).Dispose();
							}
						}
					}
					finally
					{
						if (num < 0 && <handler>5__2 != null)
						{
							((global::System.IDisposable)<handler>5__2).Dispose();
						}
					}
				}
				catch (global::System.Exception exception)
				{
					<>1__state = -2;
					<>8__1 = null;
					<handler>5__2 = null;
					((AsyncTaskMethodBuilder)(ref <>t__builder)).SetException(exception);
				}
			}

			[DebuggerHidden]
			private void SetStateMachine(IAsyncStateMachine stateMachine)
			{
				((AsyncTaskMethodBuilder)(ref <>t__builder)).SetStateMachine(stateMachine);
			}
		}

		[StructLayout((LayoutKind)3)]
		private struct <<<Main>$>b__3>d : IAsyncStateMachine
		{
			public int <>1__state;

			public AsyncTaskMethodBuilder<IResult> <>t__builder;

			public HttpContext ctx;

			public <>c__DisplayClass0_0 <>4__this;

			private TaskAwaiter<IResult> <>u__1;

			private void MoveNext()
			{
				//IL_010c: Unknown result type (might be due to invalid IL or missing references)
				//IL_0111: Unknown result type (might be due to invalid IL or missing references)
				//IL_0119: Unknown result type (might be due to invalid IL or missing references)
				//IL_009e: Unknown result type (might be due to invalid IL or missing references)
				//IL_00a3: Unknown result type (might be due to invalid IL or missing references)
				//IL_00da: Unknown result type (might be due to invalid IL or missing references)
				//IL_00df: Unknown result type (might be due to invalid IL or missing references)
				//IL_00f4: Unknown result type (might be due to invalid IL or missing references)
				//IL_00f6: Unknown result type (might be due to invalid IL or missing references)
				int num = <>1__state;
				<>c__DisplayClass0_0 <>c__DisplayClass0_ = <>4__this;
				IResult result;
				try
				{
					TaskAwaiter<IResult> val;
					if (num == 0)
					{
						val = <>u__1;
						<>u__1 = default(TaskAwaiter<IResult>);
						num = (<>1__state = -1);
						goto IL_0128;
					}
					bool flag = ctx.Request.Query.ContainsKey("ReturnUrl");
					bool flag2 = ctx.Request.Query.ContainsKey("secret");
					if (flag || flag2)
					{
						string role = ((((object)ctx.Request.Query["secret"]/*cast due to .constrained prefix*/).ToString() == <>c__DisplayClass0_.adminSecret) ? "admin" : "user");
						val = <<Main>$>g__SignInAs|0_2(ctx, role).GetAwaiter();
						if (!val.IsCompleted)
						{
							num = (<>1__state = 0);
							<>u__1 = val;
							<>t__builder.AwaitUnsafeOnCompleted<TaskAwaiter<IResult>, <<<Main>$>b__3>d>(ref val, ref this);
							return;
						}
						goto IL_0128;
					}
					result = Results.File(Path.Combine(<>c__DisplayClass0_.app.Environment.WebRootPath, "login.html"), "text/html", (string)null, (DateTimeOffset?)null, (EntityTagHeaderValue)null, false);
					goto end_IL_000e;
					IL_0128:
					IResult result2 = val.GetResult();
					result = result2;
					end_IL_000e:;
				}
				catch (global::System.Exception exception)
				{
					<>1__state = -2;
					<>t__builder.SetException(exception);
					return;
				}
				<>1__state = -2;
				<>t__builder.SetResult(result);
			}

			[DebuggerHidden]
			private void SetStateMachine(IAsyncStateMachine stateMachine)
			{
				<>t__builder.SetStateMachine(stateMachine);
			}
		}

		public WebApplication app;

		public string adminSecret;

		public string internalFlag;

		public byte[] capabilityKey;

		public string resourcePath;

		public ConcurrentDictionary<string, TokenRecord> tokenStore;

		public ConcurrentQueue<string> submitQueue;

		[AsyncStateMachine(typeof(<<<Main>$>b__3>d))]
		internal async global::System.Threading.Tasks.Task<IResult> <<Main>$>b__3(HttpContext ctx)
		{
			//IL_0002: Unknown result type (might be due to invalid IL or missing references)
			//IL_0007: Unknown result type (might be due to invalid IL or missing references)
			bool flag = ctx.Request.Query.ContainsKey("ReturnUrl");
			bool flag2 = ctx.Request.Query.ContainsKey("secret");
			if (!flag && !flag2)
			{
				return Results.File(Path.Combine(app.Environment.WebRootPath, "login.html"), "text/html", (string)null, (DateTimeOffset?)null, (EntityTagHeaderValue)null, false);
			}
			string role = ((((object)ctx.Request.Query["secret"]/*cast due to .constrained prefix*/).ToString() == adminSecret) ? "admin" : "user");
			return await <<Main>$>g__SignInAs|0_2(ctx, role);
		}

		internal IResult <<Main>$>b__7()
		{
			return Results.Text(internalFlag, (string)null, (Encoding)null, (int?)null);
		}

		internal string <<Main>$>g__SignCapability|11(string resource, string token, string nonce, long ts)
		{
			//IL_0006: Unknown result type (might be due to invalid IL or missing references)
			//IL_000c: Expected O, but got Unknown
			HMACSHA256 val = new HMACSHA256(capabilityKey);
			try
			{
				byte[] bytes = ((HashAlgorithm)val).ComputeHash(Encoding.UTF8.GetBytes(<<Main>$>g__CapabilityMessage|0_10(resource, token, nonce, ts)));
				return <<Main>$>g__Base64UrlEncode|0_8(bytes);
			}
			finally
			{
				((global::System.IDisposable)val)?.Dispose();
			}
		}

		internal string <<Main>$>g__CreateCapability|12()
		{
			//IL_001a: Unknown result type (might be due to invalid IL or missing references)
			//IL_001f: Unknown result type (might be due to invalid IL or missing references)
			string text = <<Main>$>g__Base64UrlEncode|0_8(RandomNumberGenerator.GetBytes(18));
			string text2 = <<Main>$>g__Base64UrlEncode|0_8(RandomNumberGenerator.GetBytes(12));
			DateTimeOffset utcNow = DateTimeOffset.UtcNow;
			long num = ((DateTimeOffset)(ref utcNow)).ToUnixTimeSeconds();
			string sig = <<Main>$>g__SignCapability|11(resourcePath, text, text2, num);
			tokenStore[text] = new TokenRecord(global::System.DateTime.UtcNow.AddSeconds(45.0), text2, num);
			return <<Main>$>g__Base64UrlEncode|0_8(JsonSerializer.SerializeToUtf8Bytes<Capability>(new Capability(resourcePath, text, text2, num, sig), (JsonSerializerOptions)null));
		}

		internal bool <<Main>$>g__TryReadCapability|13(string packed, out Capability capability, out string error)
		{
			//IL_00a8: Unknown result type (might be due to invalid IL or missing references)
			//IL_00ad: Unknown result type (might be due to invalid IL or missing references)
			capability = new Capability("", "", "", 0L, "");
			error = "invalid capability";
			if (string.IsNullOrWhiteSpace(packed) || packed.Length > 1024)
			{
				return false;
			}
			try
			{
				capability = JsonSerializer.Deserialize<Capability>(global::System.ReadOnlySpan<byte>.op_Implicit(<<Main>$>g__Base64UrlDecode|0_9(packed)), (JsonSerializerOptions)null) ?? capability;
			}
			catch
			{
				return false;
			}
			if (capability.r != resourcePath)
			{
				error = "wrong resource";
				return false;
			}
			if (string.IsNullOrEmpty(capability.t) || string.IsNullOrEmpty(capability.n) || string.IsNullOrEmpty(capability.sig))
			{
				return false;
			}
			DateTimeOffset utcNow = DateTimeOffset.UtcNow;
			long num = ((DateTimeOffset)(ref utcNow)).ToUnixTimeSeconds();
			if (capability.ts < num - 60 || capability.ts > num + 60)
			{
				error = "stale capability";
				return false;
			}
			string value = <<Main>$>g__SignCapability|11(capability.r, capability.t, capability.n, capability.ts);
			try
			{
				if (!CryptographicOperations.FixedTimeEquals(global::System.ReadOnlySpan<byte>.op_Implicit(<<Main>$>g__Base64UrlDecode|0_9(value)), global::System.ReadOnlySpan<byte>.op_Implicit(<<Main>$>g__Base64UrlDecode|0_9(capability.sig))))
				{
					error = "bad signature";
					return false;
				}
			}
			catch
			{
				return false;
			}
			TokenRecord tokenRecord = default(TokenRecord);
			if (!tokenStore.TryRemove(capability.t, ref tokenRecord) || tokenRecord.Expiry < global::System.DateTime.UtcNow || tokenRecord.Nonce != capability.n || tokenRecord.Timestamp != capability.ts)
			{
				error = "expired or used capability";
				return false;
			}
			return true;
		}

		internal IResult <<Main>$>b__14(HttpContext ctx)
		{
			return Results.Json(new
			{
				capability = <<Main>$>g__CreateCapability|12()
			}, (JsonSerializerOptions)null, (string)null, (int?)null);
		}

		[AsyncStateMachine(typeof(<<<Main>$>b__15>d))]
		internal async global::System.Threading.Tasks.Task<IResult> <<Main>$>b__15(HttpContext ctx)
		{
			//IL_0002: Unknown result type (might be due to invalid IL or missing references)
			//IL_0007: Unknown result type (might be due to invalid IL or missing references)
			StreamReader reader = new StreamReader(ctx.Request.Body);
			try
			{
				string text = (await ((TextReader)reader).ReadToEndAsync()).Trim();
				string text2 = (string.IsNullOrEmpty(text) ? ((object)ctx.Request.Query["url"]/*cast due to .constrained prefix*/).ToString() : text);
				if (string.IsNullOrEmpty(text2))
				{
					return Results.BadRequest<string>("missing url");
				}
				if (text2.Length > 2048)
				{
					return Results.BadRequest<string>("url too long");
				}
				if (text2.Contains('\r') || text2.Contains('\n') || text2.Contains('#'))
				{
					return Results.BadRequest<string>("invalid url");
				}
				if (!text2.StartsWith('/'))
				{
					text2 = "/" + text2;
				}
				if (text2.StartsWith("//", (StringComparison)4))
				{
					return Results.BadRequest<string>("same-origin path required");
				}
				submitQueue.Enqueue(text2);
				return Results.Text("queued", (string)null, (Encoding)null, (int?)null);
			}
			finally
			{
				((global::System.IDisposable)reader)?.Dispose();
			}
		}

		[AsyncStateMachine(typeof(<<<Main>$>b__17>d))]
		internal async global::System.Threading.Tasks.Task<IResult> <<Main>$>b__17(HttpContext ctx)
		{
			//IL_0002: Unknown result type (might be due to invalid IL or missing references)
			//IL_0007: Unknown result type (might be due to invalid IL or missing references)
			string text = ((object)ctx.Request.Query["target"]/*cast due to .constrained prefix*/).ToString();
			string text2 = ((object)ctx.Request.Query["cap"]/*cast due to .constrained prefix*/).ToString();
			if (string.IsNullOrEmpty(text))
			{
				return Results.BadRequest<string>("missing target");
			}
			if (string.IsNullOrEmpty(text2))
			{
				return Results.BadRequest<string>("missing capability");
			}
			Uri val = default(Uri);
			if (!Uri.TryCreate(text, (UriKind)1, ref val))
			{
				return Results.BadRequest<string>("invalid target url");
			}
			if (val.Scheme != "http" && val.Scheme != "https")
			{
				return Results.BadRequest<string>("invalid scheme");
			}
			if (!<<Main>$>g__IsLoopbackHost|0_16(val.Host))
			{
				return Results.BadRequest<string>("only loopback targets allowed");
			}
			if (!<<Main>$>g__TryReadCapability|13(text2, out Capability _, out string error))
			{
				return Results.BadRequest<string>(error);
			}
			HttpClientHandler val2 = new HttpClientHandler
			{
				AllowAutoRedirect = false
			};
			HttpClient http = new HttpClient((HttpMessageHandler)(object)val2)
			{
				Timeout = TimeSpan.FromSeconds(5L)
			};
			try
			{
				_ = 1;
				try
				{
					HttpResponseMessage resp = await http.GetAsync(val);
					try
					{
						return Results.Text(await resp.Content.ReadAsStringAsync(), (string)null, (Encoding)null, (int?)null);
					}
					finally
					{
						((global::System.IDisposable)resp)?.Dispose();
					}
				}
				catch
				{
					return Results.BadRequest<string>("fetch failed");
				}
			}
			finally
			{
				((global::System.IDisposable)http)?.Dispose();
			}
		}

		[AsyncStateMachine(typeof(<<<Main>$>b__18>d))]
		internal global::System.Threading.Tasks.Task? <<Main>$>b__18()
		{
			//IL_0002: Unknown result type (might be due to invalid IL or missing references)
			//IL_0007: Unknown result type (might be due to invalid IL or missing references)
			<<<Main>$>b__18>d <<<Main>$>b__18>d = default(<<<Main>$>b__18>d);
			<<<Main>$>b__18>d.<>t__builder = AsyncTaskMethodBuilder.Create();
			<<<Main>$>b__18>d.<>4__this = this;
			<<<Main>$>b__18>d.<>1__state = -1;
			((AsyncTaskMethodBuilder)(ref <<<Main>$>b__18>d.<>t__builder)).Start<<<<Main>$>b__18>d>(ref <<<Main>$>b__18>d);
			return ((AsyncTaskMethodBuilder)(ref <<<Main>$>b__18>d.<>t__builder)).Task;
		}
	}

	[CompilerGenerated]
	private sealed class <>c__DisplayClass0_1
	{
		public HttpClient http;

		public <>c__DisplayClass0_0 CS$<>8__locals1;
	}

	private static void <Main>$(string[] args)
	{
		//IL_0015: Unknown result type (might be due to invalid IL or missing references)
		//IL_001a: Unknown result type (might be due to invalid IL or missing references)
		//IL_0150: Unknown result type (might be due to invalid IL or missing references)
		//IL_0155: Unknown result type (might be due to invalid IL or missing references)
		//IL_015b: Expected O, but got Unknown
		//IL_01f9: Unknown result type (might be due to invalid IL or missing references)
		//IL_01fe: Unknown result type (might be due to invalid IL or missing references)
		<>c__DisplayClass0_0 CS$<>8__locals31 = new <>c__DisplayClass0_0();
		string text = Environment.GetEnvironmentVariable("ADMIN_SECRET");
		Guid val;
		if (text == null)
		{
			val = Guid.NewGuid();
			text = ((Guid)(ref val)).ToString("N");
		}
		CS$<>8__locals31.adminSecret = text;
		string internalFlag = Environment.GetEnvironmentVariable("FLAG") ?? "NHNC{TEST}";
		WebApplicationBuilder val2 = WebApplication.CreateBuilder(args);
		CookieExtensions.AddCookie(AuthenticationServiceCollectionExtensions.AddAuthentication(val2.Services, "Cookies"), (Action<CookieAuthenticationOptions>)delegate(CookieAuthenticationOptions options)
		{
			//IL_0006: Unknown result type (might be due to invalid IL or missing references)
			//IL_0016: Unknown result type (might be due to invalid IL or missing references)
			options.LoginPath = PathString.op_Implicit("/login");
			options.LogoutPath = PathString.op_Implicit("/logout");
			options.ReturnUrlParameter = "ReturnUrl";
			options.Cookie.HttpOnly = true;
			options.Cookie.SameSite = (SameSiteMode)1;
		});
		PolicyServiceCollectionExtensions.AddAuthorization(val2.Services, (Action<AuthorizationOptions>)delegate(AuthorizationOptions o)
		{
			o.AddPolicy("AdminOnly", (Action<AuthorizationPolicyBuilder>)delegate(AuthorizationPolicyBuilder p)
			{
				p.RequireClaim("http://schemas.microsoft.com/ws/2008/06/identity/claims/role", new string[1] { "admin" });
			});
		});
		CS$<>8__locals31.app = val2.Build();
		DefaultFilesExtensions.UseDefaultFiles((IApplicationBuilder)(object)CS$<>8__locals31.app);
		StaticFileExtensions.UseStaticFiles((IApplicationBuilder)(object)CS$<>8__locals31.app);
		AuthAppBuilderExtensions.UseAuthentication((IApplicationBuilder)(object)CS$<>8__locals31.app);
		AuthorizationAppBuilderExtensions.UseAuthorization((IApplicationBuilder)(object)CS$<>8__locals31.app);
		EndpointRouteBuilderExtensions.MapGet((IEndpointRouteBuilder)(object)CS$<>8__locals31.app, "/login", (global::System.Delegate)(object)(Func<HttpContext, global::System.Threading.Tasks.Task<IResult>>)([AsyncStateMachine(typeof(<>c__DisplayClass0_0.<<<Main>$>b__3>d))] async (HttpContext ctx) =>
		{
			//IL_0002: Unknown result type (might be due to invalid IL or missing references)
			//IL_0007: Unknown result type (might be due to invalid IL or missing references)
			bool flag = ctx.Request.Query.ContainsKey("ReturnUrl");
			bool flag2 = ctx.Request.Query.ContainsKey("secret");
			if (!flag && !flag2)
			{
				return Results.File(Path.Combine(CS$<>8__locals31.app.Environment.WebRootPath, "login.html"), "text/html", (string)null, (DateTimeOffset?)null, (EntityTagHeaderValue)null, false);
			}
			string role = ((((object)ctx.Request.Query["secret"]/*cast due to .constrained prefix*/).ToString() == CS$<>8__locals31.adminSecret) ? "admin" : "user");
			return await SignInAs(ctx, role);
		}));
		EndpointRouteBuilderExtensions.MapPost((IEndpointRouteBuilder)(object)CS$<>8__locals31.app, "/login", (global::System.Delegate)(object)(Func<HttpContext, global::System.Threading.Tasks.Task<IResult>>)([AsyncStateMachine(typeof(<>c.<<<Main>$>b__0_4>d))] async (HttpContext ctx) =>
		{
			//IL_0002: Unknown result type (might be due to invalid IL or missing references)
			//IL_0007: Unknown result type (might be due to invalid IL or missing references)
			await ctx.Request.ReadFormAsync(default(CancellationToken));
			return await SignInAs(ctx, "user");
		}));
		WebApplication obj = CS$<>8__locals31.app;
		object obj2 = <>c.<>9__0_5;
		if (obj2 == null)
		{
			RequestDelegate val3 = [AsyncStateMachine(typeof(<>c.<<<Main>$>b__0_5>d))] (HttpContext ctx) =>
			{
				//IL_0002: Unknown result type (might be due to invalid IL or missing references)
				//IL_0007: Unknown result type (might be due to invalid IL or missing references)
				<>c.<<<Main>$>b__0_5>d <<<Main>$>b__0_5>d = default(<>c.<<<Main>$>b__0_5>d);
				<<<Main>$>b__0_5>d.<>t__builder = AsyncTaskMethodBuilder.Create();
				<<<Main>$>b__0_5>d.ctx = ctx;
				<<<Main>$>b__0_5>d.<>1__state = -1;
				((AsyncTaskMethodBuilder)(ref <<<Main>$>b__0_5>d.<>t__builder)).Start<<>c.<<<Main>$>b__0_5>d>(ref <<<Main>$>b__0_5>d);
				return ((AsyncTaskMethodBuilder)(ref <<<Main>$>b__0_5>d.<>t__builder)).Task;
			};
			<>c.<>9__0_5 = val3;
			obj2 = (object)val3;
		}
		EndpointRouteBuilderExtensions.MapGet((IEndpointRouteBuilder)(object)obj, "/logout", (RequestDelegate)obj2);
		EndpointRouteBuilderExtensions.MapGet((IEndpointRouteBuilder)(object)CS$<>8__locals31.app, "/whoami", (global::System.Delegate)(object)(Func<HttpContext, IResult>)delegate(HttpContext ctx)
		{
			ClaimsPrincipal user = ctx.User;
			if (user != null)
			{
				IIdentity identity = user.Identity;
				if (((identity != null) ? new bool?(identity.IsAuthenticated) : ((bool?)null)) == true)
				{
					string text2 = ctx.User.Identity.Name ?? "?";
					Claim obj3 = ctx.User.FindFirst("http://schemas.microsoft.com/ws/2008/06/identity/claims/role");
					string text3 = ((obj3 != null) ? obj3.Value : null) ?? "user";
					return Results.Text(text2 + ":" + text3, (string)null, (Encoding)null, (int?)null);
				}
			}
			return Results.Text("anonymous", (string)null, (Encoding)null, (int?)null);
		});
		CS$<>8__locals31.internalFlag = internalFlag;
		WebApplicationBuilder val4 = WebApplication.CreateBuilder(new string[0]);
		HostingAbstractionsWebHostBuilderExtensions.UseUrls((IWebHostBuilder)(object)val4.WebHost, new string[1] { "http://127.0.0.1:9000" });
		WebApplication val5 = val4.Build();
		EndpointRouteBuilderExtensions.MapGet((IEndpointRouteBuilder)(object)val5, "/flag", (global::System.Delegate)(object)(Func<IResult>)(() => Results.Text(CS$<>8__locals31.internalFlag, (string)null, (Encoding)null, (int?)null)));
		val5.RunAsync((string)null);
		CS$<>8__locals31.tokenStore = new ConcurrentDictionary<string, TokenRecord>();
		val = Guid.NewGuid();
		CS$<>8__locals31.resourcePath = "/" + ((Guid)(ref val)).ToString("N").Substring(0, 14);
		CS$<>8__locals31.capabilityKey = RandomNumberGenerator.GetBytes(32);
		AuthorizationEndpointConventionBuilderExtensions.RequireAuthorization<RouteHandlerBuilder>(EndpointRouteBuilderExtensions.MapGet((IEndpointRouteBuilder)(object)CS$<>8__locals31.app, "/admin/hint-token", (global::System.Delegate)(object)(Func<HttpContext, IResult>)((HttpContext ctx) => Results.Json(new
		{
			capability = CreateCapability()
		}, (JsonSerializerOptions)null, (string)null, (int?)null))), new string[1] { "AdminOnly" });
		CS$<>8__locals31.submitQueue = new ConcurrentQueue<string>();
		EndpointRouteBuilderExtensions.MapPost((IEndpointRouteBuilder)(object)CS$<>8__locals31.app, "/submit", (global::System.Delegate)(object)(Func<HttpContext, global::System.Threading.Tasks.Task<IResult>>)([AsyncStateMachine(typeof(<>c__DisplayClass0_0.<<<Main>$>b__15>d))] async (HttpContext ctx) =>
		{
			//IL_0002: Unknown result type (might be due to invalid IL or missing references)
			//IL_0007: Unknown result type (might be due to invalid IL or missing references)
			StreamReader reader = new StreamReader(ctx.Request.Body);
			try
			{
				string text2 = (await ((TextReader)reader).ReadToEndAsync()).Trim();
				string text3 = (string.IsNullOrEmpty(text2) ? ((object)ctx.Request.Query["url"]/*cast due to .constrained prefix*/).ToString() : text2);
				if (string.IsNullOrEmpty(text3))
				{
					return Results.BadRequest<string>("missing url");
				}
				if (text3.Length > 2048)
				{
					return Results.BadRequest<string>("url too long");
				}
				if (text3.Contains('\r') || text3.Contains('\n') || text3.Contains('#'))
				{
					return Results.BadRequest<string>("invalid url");
				}
				if (!text3.StartsWith('/'))
				{
					text3 = "/" + text3;
				}
				if (text3.StartsWith("//", (StringComparison)4))
				{
					return Results.BadRequest<string>("same-origin path required");
				}
				CS$<>8__locals31.submitQueue.Enqueue(text3);
				return Results.Text("queued", (string)null, (Encoding)null, (int?)null);
			}
			finally
			{
				((global::System.IDisposable)reader)?.Dispose();
			}
		}));
		EndpointRouteBuilderExtensions.MapGet((IEndpointRouteBuilder)(object)CS$<>8__locals31.app, CS$<>8__locals31.resourcePath, (global::System.Delegate)(object)(Func<HttpContext, global::System.Threading.Tasks.Task<IResult>>)([AsyncStateMachine(typeof(<>c__DisplayClass0_0.<<<Main>$>b__17>d))] async (HttpContext ctx) =>
		{
			//IL_0002: Unknown result type (might be due to invalid IL or missing references)
			//IL_0007: Unknown result type (might be due to invalid IL or missing references)
			string text2 = ((object)ctx.Request.Query["target"]/*cast due to .constrained prefix*/).ToString();
			string text3 = ((object)ctx.Request.Query["cap"]/*cast due to .constrained prefix*/).ToString();
			if (string.IsNullOrEmpty(text2))
			{
				return Results.BadRequest<string>("missing target");
			}
			if (string.IsNullOrEmpty(text3))
			{
				return Results.BadRequest<string>("missing capability");
			}
			Uri val6 = default(Uri);
			if (!Uri.TryCreate(text2, (UriKind)1, ref val6))
			{
				return Results.BadRequest<string>("invalid target url");
			}
			if (val6.Scheme != "http" && val6.Scheme != "https")
			{
				return Results.BadRequest<string>("invalid scheme");
			}
			if (!IsLoopbackHost(val6.Host))
			{
				return Results.BadRequest<string>("only loopback targets allowed");
			}
			if (!TryReadCapability(text3, out var _, out var error))
			{
				return Results.BadRequest<string>(error);
			}
			HttpClientHandler val7 = new HttpClientHandler
			{
				AllowAutoRedirect = false
			};
			HttpClient http = new HttpClient((HttpMessageHandler)(object)val7)
			{
				Timeout = TimeSpan.FromSeconds(5L)
			};
			try
			{
				_ = 1;
				try
				{
					HttpResponseMessage resp = await http.GetAsync(val6);
					try
					{
						return Results.Text(await resp.Content.ReadAsStringAsync(), (string)null, (Encoding)null, (int?)null);
					}
					finally
					{
						((global::System.IDisposable)resp)?.Dispose();
					}
				}
				catch
				{
					return Results.BadRequest<string>("fetch failed");
				}
			}
			finally
			{
				((global::System.IDisposable)http)?.Dispose();
			}
		}));
		global::System.Threading.Tasks.Task.Run((Func<global::System.Threading.Tasks.Task>)([AsyncStateMachine(typeof(<>c__DisplayClass0_0.<<<Main>$>b__18>d))] () =>
		{
			//IL_0002: Unknown result type (might be due to invalid IL or missing references)
			//IL_0007: Unknown result type (might be due to invalid IL or missing references)
			<>c__DisplayClass0_0.<<<Main>$>b__18>d <<<Main>$>b__18>d = default(<>c__DisplayClass0_0.<<<Main>$>b__18>d);
			<<<Main>$>b__18>d.<>t__builder = AsyncTaskMethodBuilder.Create();
			<<<Main>$>b__18>d.<>4__this = CS$<>8__locals31;
			<<<Main>$>b__18>d.<>1__state = -1;
			((AsyncTaskMethodBuilder)(ref <<<Main>$>b__18>d.<>t__builder)).Start<<>c__DisplayClass0_0.<<<Main>$>b__18>d>(ref <<<Main>$>b__18>d);
			return ((AsyncTaskMethodBuilder)(ref <<<Main>$>b__18>d.<>t__builder)).Task;
		}));
		CS$<>8__locals31.app.Run("http://0.0.0.0:5000");
		[CompilerGenerated]
		static byte[] Base64UrlDecode(string value)
		{
			string text2 = value.Replace('-', '+').Replace('_', '/');
			text2 = text2.PadRight(text2.Length + (4 - text2.Length % 4) % 4, '=');
			return Convert.FromBase64String(text2);
		}
		[CompilerGenerated]
		static string Base64UrlEncode(byte[] bytes)
		{
			return Convert.ToBase64String(bytes).TrimEnd('=').Replace('+', '-')
				.Replace('/', '_');
		}
		[CompilerGenerated]
		static string CapabilityMessage(string resource, string token, string nonce, long ts)
		{
			<>y__InlineArray4<string> buffer = default(<>y__InlineArray4<string>);
			<PrivateImplementationDetails>.InlineArrayElementRef<<>y__InlineArray4<string>, string>(ref buffer, 0) = resource;
			<PrivateImplementationDetails>.InlineArrayElementRef<<>y__InlineArray4<string>, string>(ref buffer, 1) = token;
			<PrivateImplementationDetails>.InlineArrayElementRef<<>y__InlineArray4<string>, string>(ref buffer, 2) = nonce;
			<PrivateImplementationDetails>.InlineArrayElementRef<<>y__InlineArray4<string>, string>(ref buffer, 3) = ts.ToString((IFormatProvider)(object)CultureInfo.InvariantCulture);
			return string.Join("\n", <PrivateImplementationDetails>.InlineArrayAsReadOnlySpan<<>y__InlineArray4<string>, string>(in buffer, 4));
		}
		string CreateCapability()
		{
			//IL_001a: Unknown result type (might be due to invalid IL or missing references)
			//IL_001f: Unknown result type (might be due to invalid IL or missing references)
			string text2 = Base64UrlEncode(RandomNumberGenerator.GetBytes(18));
			string text3 = Base64UrlEncode(RandomNumberGenerator.GetBytes(12));
			DateTimeOffset utcNow = DateTimeOffset.UtcNow;
			long num = ((DateTimeOffset)(ref utcNow)).ToUnixTimeSeconds();
			string sig = SignCapability(CS$<>8__locals31.resourcePath, text2, text3, num);
			CS$<>8__locals31.tokenStore[text2] = new TokenRecord(global::System.DateTime.UtcNow.AddSeconds(45.0), text3, num);
			return Base64UrlEncode(JsonSerializer.SerializeToUtf8Bytes<Capability>(new Capability(CS$<>8__locals31.resourcePath, text2, text3, num, sig), (JsonSerializerOptions)null));
		}
		[CompilerGenerated]
		static bool IsLoopbackHost(string host)
		{
			//IL_00a3: Unknown result type (might be due to invalid IL or missing references)
			//IL_00a9: Invalid comparison between Unknown and I4
			if (string.IsNullOrEmpty(host))
			{
				return true;
			}
			host = host.Trim(new char[2] { '[', ']' }).ToLowerInvariant();
			if (host == "localhost")
			{
				return true;
			}
			IPAddress val6 = default(IPAddress);
			if (IPAddress.TryParse(host, ref val6))
			{
				if (IPAddress.IsLoopback(val6))
				{
					return true;
				}
				if (((object)val6).Equals((object)IPAddress.Any) || ((object)val6).Equals((object)IPAddress.IPv6Any))
				{
					return true;
				}
			}
			try
			{
				IPAddress[] hostAddresses = Dns.GetHostAddresses(host);
				foreach (IPAddress val7 in hostAddresses)
				{
					if (IPAddress.IsLoopback(val7))
					{
						return true;
					}
					if (((object)val7).Equals((object)IPAddress.Any) || ((object)val7).Equals((object)IPAddress.IPv6Any))
					{
						return true;
					}
					if ((int)val7.AddressFamily == 2)
					{
						byte[] addressBytes = val7.GetAddressBytes();
						if (addressBytes[0] == 127)
						{
							return true;
						}
						if (addressBytes[0] == 0)
						{
							return true;
						}
					}
				}
			}
			catch
			{
				return true;
			}
			return false;
		}
		string SignCapability(string resource, string token, string nonce, long ts)
		{
			//IL_0006: Unknown result type (might be due to invalid IL or missing references)
			//IL_000c: Expected O, but got Unknown
			HMACSHA256 val6 = new HMACSHA256(CS$<>8__locals31.capabilityKey);
			try
			{
				byte[] bytes = ((HashAlgorithm)val6).ComputeHash(Encoding.UTF8.GetBytes(CapabilityMessage(resource, token, nonce, ts)));
				return Base64UrlEncode(bytes);
			}
			finally
			{
				((global::System.IDisposable)val6)?.Dispose();
			}
		}
		[AsyncStateMachine(typeof(<<<Main>$>g__SignInAs|0_2>d))]
		[CompilerGenerated]
		static async global::System.Threading.Tasks.Task<IResult> SignInAs(HttpContext ctx, string role)
		{
			//IL_0002: Unknown result type (might be due to invalid IL or missing references)
			//IL_0007: Unknown result type (might be due to invalid IL or missing references)
			string name = ((role == "admin") ? "admin" : "victim");
			List<Claim> obj3 = new List<Claim>();
			obj3.Add(new Claim("http://schemas.xmlsoap.org/ws/2005/05/identity/claims/name", name));
			obj3.Add(new Claim("http://schemas.microsoft.com/ws/2008/06/identity/claims/role", role));
			List<Claim> val6 = obj3;
			ClaimsIdentity val7 = new ClaimsIdentity((global::System.Collections.Generic.IEnumerable<Claim>)val6, "Cookies");
			ClaimsPrincipal val8 = new ClaimsPrincipal((IIdentity)(object)val7);
			await AuthenticationHttpContextExtensions.SignInAsync(ctx, "Cookies", val8);
			return Results.Text("signed in as " + name, (string)null, (Encoding)null, (int?)null);
		}
		bool TryReadCapability(string packed, out Capability capability, out string error)
		{
			//IL_00a8: Unknown result type (might be due to invalid IL or missing references)
			//IL_00ad: Unknown result type (might be due to invalid IL or missing references)
			capability = new Capability("", "", "", 0L, "");
			error = "invalid capability";
			if (string.IsNullOrWhiteSpace(packed) || packed.Length > 1024)
			{
				return false;
			}
			try
			{
				capability = JsonSerializer.Deserialize<Capability>(global::System.ReadOnlySpan<byte>.op_Implicit(Base64UrlDecode(packed)), (JsonSerializerOptions)null) ?? capability;
			}
			catch
			{
				return false;
			}
			if (capability.r != CS$<>8__locals31.resourcePath)
			{
				error = "wrong resource";
				return false;
			}
			if (string.IsNullOrEmpty(capability.t) || string.IsNullOrEmpty(capability.n) || string.IsNullOrEmpty(capability.sig))
			{
				return false;
			}
			DateTimeOffset utcNow = DateTimeOffset.UtcNow;
			long num = ((DateTimeOffset)(ref utcNow)).ToUnixTimeSeconds();
			if (capability.ts < num - 60 || capability.ts > num + 60)
			{
				error = "stale capability";
				return false;
			}
			string value = SignCapability(capability.r, capability.t, capability.n, capability.ts);
			try
			{
				if (!CryptographicOperations.FixedTimeEquals(global::System.ReadOnlySpan<byte>.op_Implicit(Base64UrlDecode(value)), global::System.ReadOnlySpan<byte>.op_Implicit(Base64UrlDecode(capability.sig))))
				{
					error = "bad signature";
					return false;
				}
			}
			catch
			{
				return false;
			}
			TokenRecord tokenRecord = default(TokenRecord);
			if (!CS$<>8__locals31.tokenStore.TryRemove(capability.t, ref tokenRecord) || tokenRecord.Expiry < global::System.DateTime.UtcNow || tokenRecord.Nonce != capability.n || tokenRecord.Timestamp != capability.ts)
			{
				error = "expired or used capability";
				return false;
			}
			return true;
		}
	}

	[AsyncStateMachine(typeof(<<<Main>$>g__SignInAs|0_2>d))]
	[CompilerGenerated]
	internal static async global::System.Threading.Tasks.Task<IResult> <<Main>$>g__SignInAs|0_2(HttpContext ctx, string role)
	{
		//IL_0002: Unknown result type (might be due to invalid IL or missing references)
		//IL_0007: Unknown result type (might be due to invalid IL or missing references)
		string name = ((role == "admin") ? "admin" : "victim");
		List<Claim> obj = new List<Claim>();
		obj.Add(new Claim("http://schemas.xmlsoap.org/ws/2005/05/identity/claims/name", name));
		obj.Add(new Claim("http://schemas.microsoft.com/ws/2008/06/identity/claims/role", role));
		List<Claim> val = obj;
		ClaimsIdentity val2 = new ClaimsIdentity((global::System.Collections.Generic.IEnumerable<Claim>)val, "Cookies");
		ClaimsPrincipal val3 = new ClaimsPrincipal((IIdentity)(object)val2);
		await AuthenticationHttpContextExtensions.SignInAsync(ctx, "Cookies", val3);
		return Results.Text("signed in as " + name, (string)null, (Encoding)null, (int?)null);
	}

	[CompilerGenerated]
	internal static string <<Main>$>g__Base64UrlEncode|0_8(byte[] bytes)
	{
		return Convert.ToBase64String(bytes).TrimEnd('=').Replace('+', '-')
			.Replace('/', '_');
	}

	[CompilerGenerated]
	internal static byte[] <<Main>$>g__Base64UrlDecode|0_9(string value)
	{
		string text = value.Replace('-', '+').Replace('_', '/');
		text = text.PadRight(text.Length + (4 - text.Length % 4) % 4, '=');
		return Convert.FromBase64String(text);
	}

	[CompilerGenerated]
	internal static string <<Main>$>g__CapabilityMessage|0_10(string resource, string token, string nonce, long ts)
	{
		<>y__InlineArray4<string> buffer = default(<>y__InlineArray4<string>);
		<PrivateImplementationDetails>.InlineArrayElementRef<<>y__InlineArray4<string>, string>(ref buffer, 0) = resource;
		<PrivateImplementationDetails>.InlineArrayElementRef<<>y__InlineArray4<string>, string>(ref buffer, 1) = token;
		<PrivateImplementationDetails>.InlineArrayElementRef<<>y__InlineArray4<string>, string>(ref buffer, 2) = nonce;
		<PrivateImplementationDetails>.InlineArrayElementRef<<>y__InlineArray4<string>, string>(ref buffer, 3) = ts.ToString((IFormatProvider)(object)CultureInfo.InvariantCulture);
		return string.Join("\n", <PrivateImplementationDetails>.InlineArrayAsReadOnlySpan<<>y__InlineArray4<string>, string>(in buffer, 4));
	}

	[CompilerGenerated]
	internal static bool <<Main>$>g__IsLoopbackHost|0_16(string host)
	{
		//IL_00a3: Unknown result type (might be due to invalid IL or missing references)
		//IL_00a9: Invalid comparison between Unknown and I4
		if (string.IsNullOrEmpty(host))
		{
			return true;
		}
		host = host.Trim(new char[2] { '[', ']' }).ToLowerInvariant();
		if (host == "localhost")
		{
			return true;
		}
		IPAddress val = default(IPAddress);
		if (IPAddress.TryParse(host, ref val))
		{
			if (IPAddress.IsLoopback(val))
			{
				return true;
			}
			if (((object)val).Equals((object)IPAddress.Any) || ((object)val).Equals((object)IPAddress.IPv6Any))
			{
				return true;
			}
		}
		try
		{
			IPAddress[] hostAddresses = Dns.GetHostAddresses(host);
			foreach (IPAddress val2 in hostAddresses)
			{
				if (IPAddress.IsLoopback(val2))
				{
					return true;
				}
				if (((object)val2).Equals((object)IPAddress.Any) || ((object)val2).Equals((object)IPAddress.IPv6Any))
				{
					return true;
				}
				if ((int)val2.AddressFamily == 2)
				{
					byte[] addressBytes = val2.GetAddressBytes();
					if (addressBytes[0] == 127)
					{
						return true;
					}
					if (addressBytes[0] == 0)
					{
						return true;
					}
				}
			}
		}
		catch
		{
			return true;
		}
		return false;
	}
}
internal sealed record TokenRecord(global::System.DateTime Expiry, string Nonce, long Timestamp)
{
	[CompilerGenerated]
	private global::System.Type EqualityContract
	{
		[CompilerGenerated]
		get
		{
			return typeof(TokenRecord);
		}
	}

	[CompilerGenerated]
	public override string ToString()
	{
		//IL_0000: Unknown result type (might be due to invalid IL or missing references)
		//IL_0006: Expected O, but got Unknown
		StringBuilder val = new StringBuilder();
		val.Append("TokenRecord");
		val.Append(" { ");
		if (PrintMembers(val))
		{
			val.Append(' ');
		}
		val.Append('}');
		return ((object)val).ToString();
	}

	[CompilerGenerated]
	private bool PrintMembers(StringBuilder builder)
	{
		RuntimeHelpers.EnsureSufficientExecutionStack();
		builder.Append("Expiry = ");
		builder.Append(((object)Expiry/*cast due to .constrained prefix*/).ToString());
		builder.Append(", Nonce = ");
		builder.Append((object)Nonce);
		builder.Append(", Timestamp = ");
		builder.Append(((object)Timestamp/*cast due to .constrained prefix*/).ToString());
		return true;
	}

	[CompilerGenerated]
	public bool Equals(TokenRecord? other)
	{
		if ((object)this != other)
		{
			if ((object)other != null && EqualityContract == other.EqualityContract && EqualityComparer<global::System.DateTime>.Default.Equals(Expiry, other.Expiry) && EqualityComparer<string>.Default.Equals(Nonce, other.Nonce))
			{
				return EqualityComparer<long>.Default.Equals(Timestamp, other.Timestamp);
			}
			return false;
		}
		return true;
	}
}
internal sealed record Capability(string r, string t, string n, long ts, string sig)
{
	[CompilerGenerated]
	private global::System.Type EqualityContract
	{
		[CompilerGenerated]
		get
		{
			return typeof(Capability);
		}
	}

	[CompilerGenerated]
	public override string ToString()
	{
		//IL_0000: Unknown result type (might be due to invalid IL or missing references)
		//IL_0006: Expected O, but got Unknown
		StringBuilder val = new StringBuilder();
		val.Append("Capability");
		val.Append(" { ");
		if (PrintMembers(val))
		{
			val.Append(' ');
		}
		val.Append('}');
		return ((object)val).ToString();
	}

	[CompilerGenerated]
	private bool PrintMembers(StringBuilder builder)
	{
		RuntimeHelpers.EnsureSufficientExecutionStack();
		builder.Append("r = ");
		builder.Append((object)r);
		builder.Append(", t = ");
		builder.Append((object)t);
		builder.Append(", n = ");
		builder.Append((object)n);
		builder.Append(", ts = ");
		builder.Append(((object)ts/*cast due to .constrained prefix*/).ToString());
		builder.Append(", sig = ");
		builder.Append((object)sig);
		return true;
	}

	[CompilerGenerated]
	public bool Equals(Capability? other)
	{
		if ((object)this != other)
		{
			if ((object)other != null && EqualityContract == other.EqualityContract && EqualityComparer<string>.Default.Equals(r, other.r) && EqualityComparer<string>.Default.Equals(t, other.t) && EqualityComparer<string>.Default.Equals(n, other.n) && EqualityComparer<long>.Default.Equals(ts, other.ts))
			{
				return EqualityComparer<string>.Default.Equals(sig, other.sig);
			}
			return false;
		}
		return true;
	}
}
[StructLayout((LayoutKind)3)]
[InlineArray(4)]
internal struct <>y__InlineArray4<T>
{
}
You are not using the latest version of the tool, please update.
Latest version is '10.1.0.8386' (yours is '9.1.0.7988')
