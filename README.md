# Authorizing a tool call after authentication

**What this project demonstrates.** A valid token lets a request reach a gateway. A downstream component still has to decide whether the caller may perform a particular action on a particular tenant's resource. The included Python example makes that decision for a single read-only tool.

| Component | Responsibility |
| --- | --- |
| Inbound authorizer | Verify the token signature using trusted keys, restrict the issuer and audience, and validate the relevant time claims. Map the authenticated tenant and grants into trusted context. |
| Gateway and execution role | Limit available targets and the cloud actions used to invoke them. Keep deployment and runtime permissions separate. |
| Resource service | Obtain the resource's tenant from its own data store. Only the server supplies this field to the policy. Apply the decision before retrieving private data or executing the tool. |

**Run the policy contract.** From this directory, run `python -m unittest -v`. No packages, credentials or network access are required. The fixtures cover same-tenant access, a cross-tenant request, missing scope, unknown action, missing identity and absent ownership. The example starts after authentication. A production integration must bind the lookup and the operation to the same tenant and resource.

**AWS mapping** · [Inbound JWT authorizer](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/inbound-jwt-authorizer.html) · [Gateway target credentials](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway-building-adding-targets-authorization.html)

## Service integration

[Read-only adapter](record_service.py) · [Integration tests](test_record_service.py)

The tool takes a record ID. Middleware supplies the verified caller and the repository supplies the owner. A denied call can perform a metadata lookup but never fetches the record body. The storage contract requires a tenant-scoped final read. Run `python -m unittest discover -v` from this directory for both the policy and integration cases. The example has no write operation or live identity provider.
