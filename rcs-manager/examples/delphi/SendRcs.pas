program SendRcs;

{$APPTYPE CONSOLE}

uses
  System.SysUtils,
  System.Net.HttpClient,
  System.Net.URLClient,
  System.JSON,
  System.Classes;

function NewUuidString: string;
var
  G: TGUID;
begin
  CreateGUID(G);
  Result := LowerCase(GUIDToString(G).Replace('{', '').Replace('}', ''));
end;

function EncodeQueryComponent(const Value: string): string;
begin
  Result := TURI.URLEncode(Value).Replace('+', '%2B');
end;

var
  AgentId, AccessToken, Phone, EncodedPhone, CapUrl, MsgUrl, BodyStr: string;
  Client: THTTPClient;
  RespCap, RespMsg: IHTTPResponse;
  ParsedVal: TJSONValue;
  CapJson, Payload, ContentMsg, Suggestion, ReplyObj: TJSONObject;
  SuggestionsArr: TJSONArray;
  BodyStream: TStringStream;
  RbmEnabled: Boolean;
begin
  AgentId := GetEnvironmentVariable('RBM_AGENT_ID');
  AccessToken := GetEnvironmentVariable('RBM_ACCESS_TOKEN');
  if ParamCount >= 1 then
    Phone := ParamStr(1)
  else
    Phone := '+5551999999999';

  if (AgentId = '') or (AccessToken = '') then
  begin
    Writeln(ErrOutput, 'Defina RBM_AGENT_ID e RBM_ACCESS_TOKEN no ambiente.');
    Halt(1);
  end;

  Client := THTTPClient.Create;
  try
    Client.ConnectionTimeout := 10000;
    Client.ResponseTimeout := 20000;
    Client.CustomHeaders['Authorization'] := 'Bearer ' + AccessToken;
    Client.ContentType := 'application/json';
    EncodedPhone := EncodeQueryComponent(Phone);

    CapUrl := Format('https://rcsbusinessmessaging.googleapis.com/v1/phones/%s/capabilities?requestId=%s&agentId=%s',
      [EncodedPhone, NewUuidString, EncodeQueryComponent(AgentId)]);
    RespCap := Client.Get(CapUrl);
    RbmEnabled := False;
    if RespCap.StatusCode = 200 then
    begin
      ParsedVal := TJSONObject.ParseJSONValue(RespCap.ContentAsString);
      try
        if ParsedVal is TJSONObject then
        begin
          CapJson := TJSONObject(ParsedVal);
          RbmEnabled := CapJson.GetValue<Boolean>('rbmEnabled', False);
        end;
      finally
        ParsedVal.Free;
      end;
    end;

    if not RbmEnabled then
    begin
      Writeln(Format('Aparelho sem suporte RCS (HTTP %d). Acionar fallback SMS.', [RespCap.StatusCode]));
      Exit;
    end;

    Payload := TJSONObject.Create;
    try
      ContentMsg := TJSONObject.Create;
      ContentMsg.AddPair('text', 'Olá! Confirmação enviada via Delphi RBM Client.');
      SuggestionsArr := TJSONArray.Create;
      Suggestion := TJSONObject.Create;
      ReplyObj := TJSONObject.Create;
      ReplyObj.AddPair('text', 'Confirmar');
      ReplyObj.AddPair('postbackData', 'DELPHI_CONFIRM');
      Suggestion.AddPair('reply', ReplyObj);
      SuggestionsArr.AddElement(Suggestion);
      ContentMsg.AddPair('suggestions', SuggestionsArr);
      Payload.AddPair('contentMessage', ContentMsg);
      BodyStr := Payload.ToJSON;
    finally
      Payload.Free;
    end;

    MsgUrl := Format('https://rcsbusinessmessaging.googleapis.com/v1/phones/%s/agentMessages?messageId=%s&agentId=%s',
      [EncodedPhone, NewUuidString, EncodeQueryComponent(AgentId)]);
    BodyStream := TStringStream.Create(BodyStr, TEncoding.UTF8);
    try
      RespMsg := Client.Post(MsgUrl, BodyStream);
      Writeln(Format('HTTP %d', [RespMsg.StatusCode]));
      Writeln(RespMsg.ContentAsString);
      if (RespMsg.StatusCode < 200) or (RespMsg.StatusCode >= 300) then
        Halt(1);
    finally
      BodyStream.Free;
    end;
  finally
    Client.Free;
  end;
end.
